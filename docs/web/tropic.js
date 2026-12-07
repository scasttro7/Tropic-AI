// TROPIC-AI mechanical checks in the browser. No network, no server: nothing leaves the page.
// Port of tropic_ai/consistency.py, domains.py (rules) and commensurability.py. Keep in sync;
// tests/test_web_parity.py compares it with the Python reference.
(function (root) {
  const RANK = {"false":0,"unknown":1,"conjectured":2,"widely-believed":3,"supported-by-analogy":4,
    "supported-by-heuristic":5,"empirically-supported":6,"empirically-replicated":7,
    "verified-computationally":8,"proven-conditionally":9,"proven":10};
  const CORE = ["claim","source","data","method","scale","period","uncertainty","interpretation","relation","anchor"];
  const L = "[\\p{L}\\p{N}_]";
  const wb = (pats) => new RegExp("(?<!" + L + ")(?:" + pats.join("|").replace(/\\w/g, L) + ")(?!" + L + ")", "iu");
  const IDENT = wb(["reproduz\\w*","reproduces?","reproduced","é idêntic[oa]","são idêntic[oa]s","is identical to","are identical to","is the same as","é o mesmo que","repete\\w*","es id[ée]ntic[oa]","son id[ée]ntic[oa]s","es lo mismo que","est identique [àa]","sont identiques","identik dengan","sama persis dengan","ist identisch mit","sind identisch mit","ist dasselbe wie","reproduziert","[وف]?يطابق","[وف]?يتطابق مع","[وف]?هو نفسه","[وف]?مطابق ل"]);
  const PROOF = wb(["prova\\w* que","comprova\\w*","demonstra\\w* conclusivamente","estabelece\\w* definitivamente","proves?","proved","demonstrates? conclusively","definitively establishes?","prueba que","demuestra\\w* de forma concluyente","prouve que","d[ée]montre\\w* de fa[cç]on concluante","membuktikan","terbukti secara pasti","beweist","belegt eindeutig","zeigt zweifelsfrei","weist definitiv nach","[وف]?يثبت أن","[وف]?أثبت","[وف]?يبرهن","[وف]?يؤكد بشكل قاطع"]);
  const CAUSAL = wb(["causa\\w*","provoca\\w*","leva\\w* a","resulta\\w* em","impulsiona\\w*","causes?","caused","leads? to","drives?","results? in","provoca\\w*","conduce a","resulta en","provoque\\w*","conduit [àa]","entra[iî]ne\\w*","cause\\w*","menyebabkan","mengakibatkan","verursacht\\w*","f[üu]hrt zu","bewirkt","l[öo]st \\w+ aus","ist ursächlich für","[وف]?يسبب","[وف]?تسبب","[وف]?يتسبب في","[وف]?يؤدي إلى","[وف]?أدى إلى"]);
  const CJK_IDENT = /完全相同|完全一致|等同于|就是同一个|与.{0,12}相同/;
  const CJK_PROOF = /证明了|证明|证实|确凿地表明|毫无疑问地表明/;
  const CJK_CAUSAL = /导致|引起|造成|致使|使得/;
  const either = (a, b) => ({ exec: (t) => a.exec(t) || b.exec(t) });
  const PROOF_ST = new Set(["proven","proven-conditionally"]);
  const IDENT_ST = new Set(["supported-by-analogy","supported-by-heuristic","conjectured","widely-believed"]);

  const IDENT_E = either(IDENT, CJK_IDENT), PROOF_E = either(PROOF, CJK_PROOF), CAUSAL_E = either(CAUSAL, CJK_CAUSAL);
  const getField = (r, f) => (CORE.includes(f) ? (r[f] || "") : ((r.extra || {})[f] || "")).toString();
  const sentences = (t) => t.split(/(?<=[.!?؟])\s+|(?<=[。！？])|\n+/).map(s => s.trim()).filter(Boolean);

  function lint(claims, narrative) {
    const out = [], sents = sentences(narrative || "");
    for (const r of claims) {
      const a = (r.anchor || "").trim().toLowerCase(); if (!a) continue;
      for (const s of sents) {
        if (!s.toLowerCase().includes(a)) continue;
        let m;
        if (IDENT_ST.has(r.status) && (m = IDENT_E.exec(s))) out.push({claim_id:r.claim_id,label:"identity-from-analogy",sentence:s,reason:`'${m[0]}' asserts identity, but the declared status is ${r.status}.`});
        if (!PROOF_ST.has(r.status) && (m = PROOF_E.exec(s))) out.push({claim_id:r.claim_id,label:"inflation",sentence:s,reason:`'${m[0]}' asserts proof, but the declared status is ${r.status}.`});
        if (r.relation === "associational" && (m = CAUSAL_E.exec(s))) out.push({claim_id:r.claim_id,label:"causal-from-correlational",sentence:s,reason:`'${m[0]}' implies causation, but the relation is declared associational.`});
      }
    }
    return out;
  }

  function ruleApplies(rule, r) {
    const w = rule.when || {};
    if (w.claim_regex && !new RegExp(w.claim_regex, "i").test(r.claim || "")) return false;
    if (w.claim_not_regex && new RegExp(w.claim_not_regex, "i").test(r.claim || "")) return false;
    for (const [f, v] of Object.entries(w.field_equals || {})) if (getField(r, f).trim().toLowerCase() !== String(v).toLowerCase()) return false;
    for (const [f, rx] of Object.entries(w.field_matches || {})) if (!new RegExp(rx, "i").test(getField(r, f))) return false;
    if (w.relation_in && !w.relation_in.includes(r.relation || "unspecified")) return false;
    if (w.status_in && !w.status_in.includes(r.status)) return false;
    if (w.min_status && RANK[r.status] < RANK[w.min_status]) return false;
    if ((w.field_empty || []).some(f => getField(r, f).trim())) return false;
    if ((w.field_present || []).some(f => !getField(r, f).trim())) return false;
    return true;
  }

  const CORE_RULES = [{id:"abduction-labeled-as-tested",when:{field_equals:{inference_mode:"abduction"},min_status:"empirically-supported",field_empty:["tested_by"]},message:"a claim that came from abduction (a proposed explanation, for example generated by a model) carries an empirical status but no recorded test; abduction proposes, only deduction of consequences and induction by test can raise the status."}];

  function applyRules(claims, profile) {
    const out = [];
    for (const r of claims) {
      for (const rule of CORE_RULES.concat(profile.rules || [])) if (ruleApplies(rule, r)) out.push({claim_id:r.claim_id,label:rule.id,sentence:r.claim,reason:rule.message});
      const miss = profile.required_fields.filter(f => !getField(r, f).trim());
      if (miss.length) out.push({claim_id:r.claim_id,label:"incomplete-chain",sentence:r.claim,reason:`required chain fields empty for domain '${profile.name}': ${miss.join(", ")}`});
    }
    return out;
  }

  const UNITS = {mm:1e-3,cm:1e-2,m:1,km:1e3,ha:1e2,"km2":1e3,"km²":1e3,"m2":1,"m²":1};
  const ORD = [["individual","indivíduo","individuo","respondent"],["household","domicílio","domicilio","família","familia"],["community","comunidade","village"],["territory","território","territorio","reserve","reserva"],["municipality","município","municipio"],["state","estado","region","região","regiao"],["biome","bioma","basin","bacia"],["global","planet","planeta"]];
  function parseScale(t) {
    t = (t || "").trim().toLowerCase();
    let m = /(\d+(?:[.,]\d+)?)\s*(km2|km²|km|ha|mm|cm|m2|m²|m)(?![\p{L}\p{N}_])/u.exec(t);
    if (m) return ["num", parseFloat(m[1].replace(",", ".")) * UNITS[m[2]]];
    for (let i = 0; i < ORD.length; i++) if (ORD[i].some(n => new RegExp("(?<!" + L + ")" + n.replace(/[.*+?^${}()|[\]\\]/g,"\\$&") + "(?!" + L + ")", "u").test(t))) return ["ord", i];
    return null;
  }
  function parsePeriod(t) {
    const ys = [...(t || "").matchAll(/(?<!\d)((?:19|20)\d{2})(?!\d)/g)].map(m => +m[1]);
    return ys.length ? [Math.min(...ys), Math.max(...ys)] : null;
  }
  function checkIntegration(claims) {
    const out = [];
    for (let i = 0; i < claims.length; i++) for (let j = i + 1; j < claims.length; j++) {
      const a = claims[i], b = claims[j], pid = a.claim_id + "|" + b.claim_id;
      const bridged = !!((a.extra || {}).bridge || (b.extra || {}).bridge);
      const note = bridged ? " A bridge is declared; the evidence-commensurability skill must judge it." : "";
      const sa = parseScale(a.scale), sb = parseScale(b.scale);
      if ((a.scale || "").trim() && (b.scale || "").trim() && (!sa || !sb)) out.push({claim_id:pid,label:"scale-unparsed",sentence:`${a.scale} / ${b.scale}`,reason:"scale not understood by the parser; compare it by hand."});
      else if (sa && sb) {
        if (sa[0] === "num" && sb[0] === "num" && Math.max(sa[1], sb[1]) / Math.max(Math.min(sa[1], sb[1]), 1e-12) >= 100) out.push({claim_id:pid,label:"scale-mismatch",sentence:`${a.scale} / ${b.scale}`,reason:`scales differ by >= 100x.${note}`});
        else if (sa[0] === "ord" && sb[0] === "ord" && Math.abs(sa[1] - sb[1]) >= 2) out.push({claim_id:pid,label:"scale-mismatch",sentence:`${a.scale} / ${b.scale}`,reason:`organisational levels ${Math.abs(sa[1]-sb[1])} steps apart.${note}`});
        else if (sa[0] !== sb[0]) out.push({claim_id:pid,label:"scale-unparsed",sentence:`${a.scale} / ${b.scale}`,reason:"one scale is numeric and the other ordinal; compare by hand."});
      }
      const pa = parsePeriod(a.period), pb = parsePeriod(b.period);
      if (pa && pb && (pa[1] < pb[0] || pb[1] < pa[0])) out.push({claim_id:pid,label:"period-mismatch",sentence:`${a.period} / ${b.period}`,reason:`periods do not overlap (gap ${Math.max(pb[0]-pa[1], pa[0]-pb[1])} years).${note}`});
    }
    return out;
  }

  function checkSourceIntegration(claims, reg) {
    const out = [], types = reg.types, logics = reg.integration_logics, comps = reg.ses_components;
    const gf = (r, f) => getField(r, f).trim();
    for (const r of claims) {
      const st = gf(r, "source_type"), cc = gf(r, "claim_class"), comp = gf(r, "ses_component");
      if (comp && !comps.includes(comp)) out.push({claim_id:r.claim_id,label:"ses-component-unknown",sentence:r.claim,reason:`'${comp}' is not in the SES vocabulary.`});
      if (cc === "causal-attribution" && !gf(r, "identification_strategy")) out.push({claim_id:r.claim_id,label:"causal-without-identification",sentence:r.claim,reason:"causal attribution declared with no identification strategy (design, comparison, mechanism evidence)."});
      if (!st) continue;
      if (!types[st]) { out.push({claim_id:r.claim_id,label:"source-type-unknown",sentence:r.claim,reason:`'${st}' is not in the source registry.`}); continue; }
      const t = types[st];
      if (cc && !t.can_support.includes(cc)) out.push({claim_id:r.claim_id,label:"construct-mismatch",sentence:r.claim,reason:`a '${st}' source measures ${t.measures}; it cannot support a claim of class '${cc}' on its own. It supports: ${t.can_support.join(", ")}.`});
      if (t.requires_sampling_frame && !gf(r, "sampling_frame")) out.push({claim_id:r.claim_id,label:"sampling-frame-missing",sentence:r.claim,reason:`'${st}' needs a stated sampling frame (who, how selected, how many) to say whom the claim is about.`});
      if (t.requires_participation_record && !gf(r, "participation_record")) out.push({claim_id:r.claim_id,label:"participation-not-recorded",sentence:r.claim,reason:`'${st}' involves people's knowledge or meanings; no record of who participated in design, consent, and in validating the interpretation.`});
    }
    const groups = {};
    for (const r of claims) { const g = gf(r, "integration_group"); if (g) (groups[g] = groups[g] || []).push(r); }
    for (const [g, ms] of Object.entries(groups)) {
      const kinds = [...new Set(ms.map(m => gf(m, "source_type")).filter(Boolean))].sort();
      if (kinds.length < 2) {
        if (kinds.length === 1 && ms.length > 1) out.push({claim_id:g,label:"single-source-type-in-group",sentence:kinds.join(", "),reason:"the group is described as integration but all claims use one source type."});
        continue;
      }
      for (const m of ms) {
        const lg = gf(m, "integration_logic");
        if (!lg) out.push({claim_id:m.claim_id,label:"integration-logic-missing",sentence:m.claim,reason:"claim is part of a group combining several source types, with no declared logic."});
        else if (!logics.includes(lg)) out.push({claim_id:m.claim_id,label:"integration-logic-unknown",sentence:m.claim,reason:`'${lg}' is not a known logic.`});
      }
    }
    return out;
  }

  function check(profile, claims, narrative) {
    let f = applyRules(claims, profile);
    if (narrative) f = f.concat(lint(claims, narrative));
    if (profile.name === "tropical") {
      f = f.concat(checkIntegration(claims));
      if (profile.source_types) f = f.concat(checkSourceIntegration(claims, profile.source_types));
    }
    return f;
  }
  root.TropicAI = { check, lint, applyRules, checkIntegration, checkSourceIntegration, parseScale, parsePeriod };
  if (typeof module !== "undefined") module.exports = root.TropicAI;
})(typeof window !== "undefined" ? window : globalThis);

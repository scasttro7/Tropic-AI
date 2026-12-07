# Guia: subir o TROPIC-AI no GitHub e gerar o DOI (passo a passo)

Conta: **github.com/scasttro7**. Repositório: **tropic-ai**. Faça pelo computador; pelo celular o envio de pastas é trabalhoso.

## 0. Antes de começar
1. Descompacte o `tropic-ai.zip` numa pasta. A pasta `tropic-ai` tem `README.md`, `tropic_ai/`, `guardrails/`, `docs/`, `tests/` etc.
2. **Nunca** coloque no repositório chaves de API, tokens do GitHub nem arquivos `*.key`. O `.gitignore` já bloqueia `*.key` e `*.pem`.
3. Opcional, para conferir: `pip install -e ".[dev]"` e `pytest`. Devem passar todos os testes.

## 1. Criar o repositório
1. Em github.com, clique em **+ → New repository**.
2. Nome: `tropic-ai`. Descrição: *Open, free, offline-capable checks for auditable AI-assisted scientific reasoning (epistemological guardrails, provenance ledger, domain packs).*
3. **Public**. **Não** marque "Add a README", ".gitignore" nem "license" (já existem aqui ou serão criados no passo 3).
4. **Create repository**.

## 2. Enviar os arquivos
**Opção A, pelo navegador (mais simples):**
1. Na página do repositório vazio, clique em **uploading an existing file**.
2. Arraste **o conteúdo** da pasta `tropic-ai` (não a pasta em si, nem o zip) para a janela. O GitHub mantém as subpastas.
3. Se passar do limite de arquivos por envio, faça em duas ou três levas (primeiro `tropic_ai/`, `tests/` e arquivos soltos; depois `guardrails/` e `docs/`).
4. Mensagem do commit: `TROPIC-AI v0.5.0`. **Commit changes**.
5. Confira se aparecem `.github/workflows/tests.yml` e `.gitignore` (arquivos começados por ponto às vezes ficam de fora do arrastar-e-soltar; se faltarem, use **Add file → Create new file** e cole o conteúdo).

**Opção B, pelo terminal (se você usa git):**
```bash
cd tropic-ai
git init -b main
git add .
git commit -m "TROPIC-AI v0.5.0"
git remote add origin https://github.com/scasttro7/tropic-ai.git
git push -u origin main
```
(O GitHub pede login pelo navegador ou um token pessoal que **só você** digita no seu computador. Não cole o token em nenhum chat.)

## 3. Escolher e adicionar a licença (decisão sua)
Sem licença, ninguém pode legalmente usar nem copiar o código. Como a meta é **gratuito, aberto e usável em qualquer país**, uma licença permissiva é o caminho natural.
- **Sugestão: Apache-2.0** (permissiva, com concessão de patente, aceita no mundo todo). Alternativa mais simples: MIT. Para os textos (README, docs, skills), a **CC BY 4.0** exige só a atribuição.
- Como adicionar com o texto oficial: **Add file → Create new file**, nomeie `LICENSE`; aparece o botão **Choose a license template**; escolha e confirme seu nome (Sabrina Castro da Silva) e o ano (2026); **Commit**.
- Depois edite o `README.md` (seção *License*) e o `CITATION.cff` (acrescente a linha `license: Apache-2.0`) para dizerem a mesma coisa.
- Consulte a UFAM/o seu núcleo de inovação se o seu vínculo de bolsa ou o projeto Amazônia+10 impõe alguma regra sobre propriedade intelectual antes de escolher.

## 4. Organizar a página do repositório
1. Na engrenagem ao lado de **About**: preencha a descrição e os **topics**: `ai-safety`, `scientific-reasoning`, `epistemology`, `provenance`, `reproducibility`, `tropical-forests`, `bioinformatics`, `legal-tech`, `drug-discovery`, `open-science`.
2. A aba **Actions** deve rodar os testes sozinha (arquivo `.github/workflows/tests.yml`). Um selo verde indica que passaram.

## 5. Publicar a versão de navegador (grátis)
1. **Settings → Pages → Build and deployment → Deploy from a branch → Branch: main, pasta /docs → Save.**
2. Em alguns minutos a página fica em `https://scasttro7.github.io/tropic-ai/web/`. Ela roda tudo no navegador e não envia dados a servidor algum.

## 6. Criar o DOI (Zenodo)
1. Entre em **zenodo.org** com **Log in with GitHub** e autorize.
2. Vá em **Account → GitHub** (ou *Upload → GitHub*) e **ative (toggle ON)** o repositório `tropic-ai`. **Faça isso antes da Release**, senão o Zenodo não captura.
3. No GitHub: **Releases → Draft a new release**. Crie a tag **`v0.5.0`**, título `TROPIC-AI v0.5.0`, descrição curta (copie o `CHANGELOG.md`). **Publish release**.
4. Em um a dois minutos o Zenodo gera o registro. Abra-o e confira título, autora (com o ORCID 0009-0001-1961-1819) e licença. O Zenodo lê o `CITATION.cff`.
5. O Zenodo cria **dois DOIs**: o do **conceito** (cobre todas as versões; use este para citar o projeto) e o da **versão** (aponta para a v0.5.0).

## 7. Colocar o DOI no repositório
1. Edite o `CITATION.cff` e acrescente `doi: 10.5281/zenodo.XXXXXXX` (o DOI do conceito).
2. Edite o `README.md`, seção *How to cite*, com o mesmo DOI. Commit.
3. Regere o dossiê em PDF se quiser incluir o DOI (me peça).

## 8. Registro com data do Experimento 01
O protocolo (`docs/EXPERIMENT_01_PROTOCOL.md`) vale como **pré-registro** porque a Release dele tem data anterior aos resultados. **Rode o experimento só depois da Release.** Se mudar alguma regra depois, registre no quadro de desvios do protocolo e faça uma nova Release.

## 9. Segurança básica
- Ative **Settings → Code security → Secret scanning** (grátis em repositório público).
- Se alguma chave vazar, **revogue-a** no provedor na hora; apagar o arquivo não basta.
- Guarde sua chave de assinatura (`my.key`) fora do repositório e faça cópia em local seguro.

# Checklist de conformidade

Uso pessoal de uma advogada para acompanhar os próprios processos, sem comercialização. Isto é um roteiro de conferência, não um parecer jurídico.

## Fontes e termos de uso

- [ ] **DataJud (API pública do CNJ):** ler o termo de uso vigente (datajud-wiki.cnj.jus.br/api-publica/termo-uso). Pontos já observados nas versões 1.1/1.2: uso só para fins legais; o usuário responde pelo uso das informações; não coletar dados pessoais de terceiros sem consentimento; respeitar o limite de requisições. O painel faz no máximo ~40 chamadas por minuto (pausa de 1,5 s) e só para processos ligados à advogada.
- [ ] **DJEN (comunica.pje.jus.br):** conferir se há termo de uso ou limite publicado. O painel faz uma busca por dia, pela OAB da própria advogada, com pausa entre páginas.
- [ ] **Sistemas dos tribunais (PJe, eproc, e-SAJ):** o painel não faz login, não contorna captcha e não baixa autos. Só abre a página de consulta para a advogada entrar com o próprio acesso.
- [ ] **Sigilo:** processos em segredo de justiça não são acessados. Aparecem só como "Sigiloso" ou "Sem acesso público".

## LGPD

- [ ] Uso pela própria advogada no exercício da profissão (base legal: exercício regular de direitos em processo, art. 7º, VI, e art. 11, II, "d"). Se o painel passar a atender outros advogados ou virar produto, refazer esta análise.
- [ ] Dados guardados apenas o necessário: número, metadados, publicações em que a OAB aparece e prazos. Nenhum perfil de pessoa é montado.
- [ ] Nada é republicado em lugar público.
- [ ] Definir por quanto tempo guardar publicações de processos encerrados (sugestão: apagar 5 anos após o arquivamento).

## Onde ficam os dados

- **Banco:** `dados/painel.db` (SQLite), na máquina onde o servidor roda. Fazer backup cifrado.
- **Segredos:** só no `.env` (chave do DataJud, SMTP). O `.env` está no `.gitignore`.
- **Senha:** só o hash scrypt no banco; sessões guardadas como SHA-256.
- **Navegador:** guarda o cookie de sessão (HttpOnly, 12 h) e as preferências do simulador e do menu (localStorage).
- **E-mail:** os alertas levam número do processo e tipo de providência, sem o texto integral da decisão.

## Segurança

- [ ] Servidor em `127.0.0.1` ou atrás de HTTPS, com `COOKIE_SEGURO=1` e usuário criado com senha forte.
- [ ] Links externos só são exibidos se forem `https` de domínios `.jus.br`.
- [ ] Atualizar dependências (`pip install -U -r requirements.txt`) a cada poucos meses.

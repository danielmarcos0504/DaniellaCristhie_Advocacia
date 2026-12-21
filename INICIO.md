# Cotaí | Guia de entrega

O painel está configurado para OAB 47853/BA, TJBA, TRT5 e TRF1. A instalação inclui a referência histórica de um processo listado em duas pautas do TJBA. O código usa FastAPI e SQLite e não contém senha inicial, certificado ou credenciais do Supabase.

## Iniciar no Windows

Com Python 3.11 ou 3.12 instalado, extraia a pasta inteira e abra o PowerShell nela. Execute os comandos a seguir. Crie o usuário somente na primeira instalação.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m backend.usuario criar daniella
.\.venv\Scripts\python.exe -m backend
```

Abra http://127.0.0.1:8000 e clique em **Consultar agora**. Nas próximas vezes use apenas o último comando. Deixe o servidor ligado para a consulta das 8h de Brasília. Abrir o HTML diretamente permite usar o simulador sem sincronização. Use um único processo servidor. Mantenha o arquivo .env fora de repositórios e pastas públicas.

## Validar antes do uso profissional

1. Confira a inscrição e os tribunais em Configurar. Compare o período e os resultados com [a consulta do DJEN](https://comunica.pje.jus.br/consulta). O teste externo recebeu HTTP 403. Se persistir no servidor de destino, use a consulta oficial e solicite orientação ao suporte do serviço. Uma falha deixa a cobertura pendente.
2. Cadastre em Configurar os números CNJ de processos conhecidos que não aparecerem no período. A janela inicial começa 15 dias antes de hoje. A OAB identifica publicações. A consulta não cobre toda a carteira. Consulte README.md sobre o cliente MNI.
3. O DataJud tenta ler a chave pública divulgada pelo CNJ. A leitura automática não funcionou no ambiente de teste. Se necessário, abra [Acesso à API Pública](https://datajud-wiki.cnj.jus.br/api-publica/acesso/), copie somente o valor da chave para DATAJUD_API_KEY no .env sem o prefixo APIKey e reinicie. Compare uma movimentação conhecida de cada tribunal com o sistema de origem. Os testes dos três destinos usaram respostas simuladas.
4. Valide cada prazo no sistema autenticado do tribunal. A extração pode perder determinações, especialmente se houver várias no mesmo texto. Revise feriados locais, suspensões e prazos em horas. A confirmação manual é indispensável. Não use o painel como única fonte de controle.
5. As manchetes vêm do [RSS do TJBA](https://www.tjba.jus.br/portal/feed/) com cache de 15 minutos. TRT5 e TRF1 têm atalhos para seus portais. O envio de e-mails depende das variáveis SMTP e do destinatário. Não foi ativado.
6. A calculadora usa cenários de alíquotas e valores nominais editáveis. Atualize limites e redutores pelo IPCA antes de simular. A hipótese de dispensa em 2026 pressupõe cumprimento das obrigações acessórias. Confira o enquadramento, os regimes especiais e as regras vigentes na [LC 214/2025](https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm). O resultado não é uma apuração fiscal.

## Para integrar ao Supabase

- Preserve os contratos HTTP de backend/app.py e as chamadas de index.html. O esquema atual está em backend/db.py. Os demais módulos também executam SQL diretamente. Migre as consultas, os parâmetros e as operações INSERT OR IGNORE para PostgreSQL com ON CONFLICT e transações.
- A instalação atual é de uma única carteira. Antes de compartilhar a base entre clientes, inclua o identificador do escritório nas tabelas, chaves de unicidade e relacionamentos. Ative RLS e teste isolamento com dois usuários. Substitua o login local pelo Supabase Auth e valide a identidade no servidor. Mantenha credenciais privilegiadas somente no servidor.
- Preserve a deduplicação por publicação e movimento, a confirmação manual dos prazos e o histórico das coletas. Use um único agendador com bloqueio por carteira. Use um banco novo.
- Avalie com cada tribunal os canais oficiais autorizados para expedientes privados. O cliente MNI requer autorização e validação em ambiente do tribunal. Não automatize ciência de intimações.

**Para a reunião, consulte APRESENTAR.md.**

# Cotaí | Painel local sem dados de exemplo

Extraia a pasta em um diretório novo. No Windows com Python 3.11 ou 3.12, execute INICIAR.cmd e crie uma senha exclusiva para o usuário local daniella. O navegador abrirá o painel local. Deixe o terminal aberto. A primeira instalação baixa as dependências. Para configuração manual e migração, consulte INICIO.md.

O banco dados/cotai-real.db começa vazio. Mantenha esta pasta e o arquivo .env privados. Não copie o banco de teste para esta versão. Cada processo informa sua origem. Um cadastro manual ou uma publicação não comprovam representação atual. Se a consulta falhar, confira os sistemas oficiais. O histórico local pode ser antigo.

## PJe e MNI

O servidor tem um cliente SOAP para a operação consultarAvisosPendentes. Só a executa para serviços configurados e incluídos nos tribunais selecionados, quando a coleta é disparada. Não consulta teor, não confirma ciência e não envia petições. Avisos não equivalem à lista de processos ativos, nem informam necessariamente o prazo. Os números encontrados apenas no MNI não são enviados ao DataJud automaticamente. Não há captura de sessão do navegador.

- [TJBA](https://www.tjba.jus.br/portal/web-service/) publica serviços de 1º e 2º graus. Solicite ao tribunal a confirmação de elegibilidade do escritório, requisitos de acesso e parâmetros da operação. Neste ambiente houve timeout e HTTP 403 ao obter os contratos dos serviços.
- [TRF1](https://www.trf1.jus.br/trf1/conteudo/NUGTI/MNI_Orienta%C3%A7%C3%B5es.pdf) exige autorização da Presidência e liberação dos IPs públicos da entidade. O documento exclui acesso de pessoas físicas.
- TRT5 permanece sem conector autenticado. A busca pública de publicações inclui o TRT5.

Somente após autorização, configure no servidor os campos MNI_<TRIBUNAL>_<GRAU>_ID e _SENHA com os valores de integração correspondentes a idConsultante e senhaConsultante, conforme orientação do tribunal. Exemplo de nomes de variáveis para o primeiro grau da Bahia: MNI_TJBA_1G_ID e MNI_TJBA_1G_SENHA. Não use a senha pessoal, certificado, código de verificação ou conta Gov.br. Restrinja o acesso à carteira de uma única advogada. Não use uma credencial institucional de escopo mais amplo. O código não filtra por OAB o retorno institucional.

Reinicie, clique em Consultar agora e confronte avisos, número e grau com o painel autenticado. A compatibilidade com os contratos reais e o escopo das credenciais ainda precisam ser validados. Não use como controle exclusivo de prazos.

## Solicitação técnica ao tribunal

Prezados, gostaríamos de confirmar se um escritório de advocacia privado pode integrar seu sistema interno ao PJe para listar avisos pendentes, processos em que a advogada está habilitada e prazos, sem registrar ciência. Quais serviços, procedimentos de cadastro, credenciais específicas, restrições de IP, limites de consulta e ambientes de homologação estão disponíveis para cada grau? Como restringir o retorno à inscrição 47853/BA? Agradecemos a orientação.

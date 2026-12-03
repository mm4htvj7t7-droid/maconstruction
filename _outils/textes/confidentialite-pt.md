# Política de privacidade do Obraçamento

Em vigor a partir de 3 de dezembro de 2026. Versão anterior: 2 de dezembro de 2026.

Esta política explica o que a aplicação Obraçamento faz com os seus dados, no iPhone, iPad e Android. Consoante o idioma, a aplicação pode ter outro nome: MaConstruction (francês), Costitecture (inglês), CuentaObra (espanhol), Obraçamento (português), Ziegeld (alemão), ContoCantiere (italiano), Stenen & Centen (neerlandês). Esta política vale para todas as suas versões.

## Em resumo

- **Nenhuma conta para criar. Nenhuma publicidade. Nenhum rastreador publicitário.** Não vendemos quaisquer dados.
- **As suas obras ficam consigo**: no seu telemóvel e na sua própria cópia de segurança iCloud ou Google. Nós não temos acesso a elas.
- **Partilha a dois**: uma cópia encriptada ponto a ponto passa pelo nosso servidor. Nem nós nem o fornecedor de alojamento a conseguimos ler.
- **Estatísticas anónimas desativadas por predefinição.** A aplicação faz-lhe uma única pergunta. Só são enviadas se responder «Partilhar».
- **Leitura de faturas no telemóvel**: nenhuma imagem é enviada para um serviço externo para ser lida.
- **Sem publicidade, sem rastreio.**
- **Compras geridas pela Apple ou pela Google.** Não vemos o seu nome nem o seu meio de pagamento.

## 1. Quem é responsável pelos seus dados

**Responsável pelo tratamento**
- Yamin Alouache, empresário em nome individual.
- Morada: 9B rue Antoine Durafour, 42420 Lorette, France.
- E-mail: discount421@outlook.fr.

**Responsável pela proteção das informações pessoais** (Quebeque e Canadá)
- Esta função é designada pelo seu título: «Responsable de la protection des renseignements personnels».
- Contacto: discount421@outlook.fr ou 9B rue Antoine Durafour, 42420 Lorette, France.

**Representantes**
- União Europeia: o editor está estabelecido em França. Não é necessário nenhum representante.
- Suíça: não foi designado nenhum representante. A lei suíça não o exige no nosso caso.
- Reino Unido: a versão 2.0 não é aí proposta de momento. A questão do representante será resolvida antes de qualquer lançamento no Reino Unido.
- Austrália e Nova Zelândia: não é exigido nenhum representante.
- Emirados Árabes Unidos e Catar: não foi designado nenhum representante.

## 2. Os nossos princípios

- Recolhemos o mínimo de dados possível.
- Nunca lemos o conteúdo das suas obras.
- Sem conta. A aplicação não cria nenhum identificador de telemóvel ou de utilizador e não utiliza identificador publicitário. No Android, os diagnósticos das bibliotecas da Google têm o seu próprio identificador, descrito no § 3.5.
- Sem publicidade, sem perfis, sem revenda, sem rastreio de uma aplicação para outra.
- Não é tomada nenhuma decisão automatizada a seu respeito.

## 3. O que a aplicação faz, tratamento a tratamento

### 3.1 O que regista fica no seu telemóvel

**Dados em causa.** Obras, fases, orçamento, despesas, notas de crédito, prazos de pagamento, orçamentos de profissionais, faturas, fotos, documentos, profissionais e respetivos contactos, lista de compras (artigos, preços registados, referências, ligações, custos de entrega), país e moeda da obra.

- Tudo é guardado na aplicação, no seu dispositivo.
- Não recebemos nada disto.
- Os dados ficam guardados enquanto não os eliminar: elimine uma obra ou desinstale a aplicação.

Se registar os contactos de um profissional, também ficam no seu telemóvel. Nunca nos são enviados.

### 3.2 Cópia de segurança no seu iCloud ou na sua Conta Google

**iPhone e iPad.** Se o iCloud estiver ativado, os seus dados, incluindo faturas e orçamentos, são sincronizados no seu iCloud privado, na Apple. Só a sua Conta Apple tem acesso a eles.

**Android.**
- A cópia de segurança do telemóvel (Google) pode conservar a base de dados e as definições da aplicação, sem os anexos (fotos e ficheiros das faturas e orçamentos). Só acontece se o telemóvel encriptar as cópias de segurança, ou seja, se tiver um código de bloqueio.
- Se a ativar, a cópia automática grava uma cópia completa (um ficheiro ZIP, anexos incluídos), no máximo uma vez por dia, no seu Google Drive ou no local que escolher. Só a sua conta tem acesso a ela.

**Cópia de segurança manual (gratuita).** Um único ficheiro contém tudo. É guardado no local que escolher.

**Quem é responsável?** Estas cópias de segurança são feitas na sua própria conta, segundo as suas definições. A Apple e a Google gerem-nas segundo as respetivas políticas. Nós não temos acesso a elas.

**Duração.** Enquanto as conservar. Pode eliminá-las nas definições da sua Conta Apple ou Conta Google.

### 3.3 Partilha a dois (Obraçamento Plus)

**Para que serve.** Acompanhar uma obra a dois, no iPhone e no Android, sem conta. Convidar requer o Obraçamento Plus; aderir é gratuito.

**Como protege os seus dados.**
- O convite cria no seu telemóvel uma chave secreta, gerada ao acaso (256 bits).
- Esta chave viaja apenas no código QR ou na ligação mostrada ao seu cônjuge. Fica colocada depois do sinal «#», que os navegadores nunca enviam a um servidor.
- Qualquer pessoa que tenha este código QR ou esta ligação pode aderir à obra. Mostre-o apenas à pessoa escolhida.
- A obra e os respetivos ficheiros são encriptados no telemóvel antes do envio (AES-256-GCM, com chaves derivadas por HKDF-SHA256). Nem nós nem o fornecedor de alojamento os conseguimos ler.
- A sincronização acontece quando a aplicação está aberta.

**O que passa pelo servidor.**
- O estado encriptado da obra, depositado por cada telemóvel.
- As faturas, orçamentos e fotos encriptados que o outro telemóvel pede.
- A impressão digital (hash) do token de acesso à partilha. O servidor nunca guarda o próprio token, nem a chave.

**O que o servidor vê.**
- Um número de partilha e um número de dispositivo, gerados aleatoriamente.
- O identificador dos documentos trocados, o tamanho dos dados e as datas das trocas.
- O endereço IP, nos registos técnicos do fornecedor de alojamento.

Não vê nenhum nome, nenhum montante, nenhum fornecedor, nenhuma fatura legível.

**Fundamento jurídico.** A execução do serviço que pede (artigo 6.º, n.º 1, alínea b), do RGPD).

**Prazos de conservação.**

| Dado | Duração |
|---|---|
| Ficheiro encriptado (fatura, orçamento, foto) | apagado assim que o outro telemóvel o recebe e, o mais tardar, ao fim de 30 dias |
| Estado encriptado da obra | enquanto a partilha for utilizada; apagado, no máximo, ao fim de 13 meses sem qualquer acesso |
| Endereço IP nos registos do fornecedor de alojamento | 1 dia |

**Parar.** Mais › «Parar a partilha neste telemóvel» apaga do servidor a cópia deste telemóvel. Quando nenhum telemóvel participa, a partilha desaparece. A sua obra fica no seu telemóvel.

### 3.4 Estatísticas de utilização anónimas

**Desativadas por predefinição.** No início, a aplicação faz uma única pergunta, «Estatísticas anónimas», com duas respostas com o mesmo destaque: «Partilhar» e «Não partilhar».
- Para um novo utilizador, a pergunta surge depois de criar a sua primeira obra.
- Enquanto não responder «Partilhar», nada é contado nem enviado.
- Se já utilizava uma versão anterior, a pergunta é-lhe feita no primeiro arranque da versão 2.0. Nada é enviado antes da sua resposta. Se já tinha desativado as estatísticas, continuam desativadas e a pergunta não é repetida.
- Pode mudar de ideias a qualquer momento, gratuitamente: Mais › Privacidade › Estatísticas anónimas.

**Para que servem.** Saber quantas pessoas utilizam a aplicação, com que frequência e que funcionalidades são mais usadas, para a melhorar. Nada mais.

**O que é enviado** para o servidor da Supabase (Frankfurt), se tiver respondido «Partilhar», sob a forma de um pequeno resumo em cada utilização:
- o tipo de telemóvel (iPhone ou Android), a versão da aplicação e a região definida no telemóvel (por exemplo, «FR»), nunca a sua localização;
- o dia; se se trata da primeira abertura ou da primeira utilização do dia;
- o número de dias desde a utilização anterior e desde a instalação (contado até 13 meses, no máximo);
- o tempo passado na aplicação;
- a modalidade utilizada: gratuita, Plus mensal, Plus anual ou Plus vitalício;
- contadores de uma lista fechada, por exemplo «obra criada», «despesa adicionada», «nota de crédito adicionada», «artigo da lista de compras adicionado», «preço registado adicionado», «orçamento de comparação escolhido», «relatório PDF», «partilha ativada», «oferta Plus consultada», «compra Plus».

**O que nunca é enviado.** Nenhum montante nem orçamento. Nenhuma fatura, nenhum orçamento de profissional, nenhuma foto. Nenhum nome de obra, de fase, de profissional, de artigo ou de fornecedor. Nenhuma referência, nenhuma ligação, nenhuma morada, nenhum contacto. Nenhum texto escrito. Nenhum identificador de telemóvel ou de utilizador.

Cada resumo tem apenas um número gerado aleatoriamente só para ele. Este número serve para não contar duas vezes o mesmo resumo se a ligação cair.

**O que é conservado.** Na receção, o resumo é somado a totais diários (por exemplo, «12 relatórios PDF a 3 de março no iPhone») e, depois, esquecido. Não é guardada nenhuma linha por telemóvel ou por pessoa.

**Fundamento jurídico.** O seu consentimento (artigo 6.º, n.º 1, alínea a), do RGPD e regras sobre o acesso às informações do telemóvel). Pode retirá-lo a qualquer momento. A retirada não põe em causa os envios já feitos.

**Prazos de conservação.**

| Dado | Onde | Duração |
|---|---|---|
| Resumos a aguardar envio (sem ligação) | no telemóvel | 30 dias no máximo, 100 resumos no máximo |
| Data de instalação e data da última utilização | no telemóvel | 13 meses no máximo |
| Resumo recebido | servidor | somado de imediato aos totais e, depois, esquecido |
| Números antiduplicação | servidor | 40 dias |
| Totais diários | servidor | 25 meses |
| Endereço IP nos registos do fornecedor de alojamento | servidor | 1 dia |

Se desativar as estatísticas, tudo o que lhes servia no telemóvel é apagado.

### 3.5 Câmara e leitura de faturas

- A câmara serve apenas, a seu pedido, para fotografar ou digitalizar as suas faturas e orçamentos e para ler o código QR de convite do seu cônjuge.
- A leitura automática (montante, data, fornecedor) é feita no telemóvel. Nenhuma imagem é enviada para um serviço externo para ser lida.
- **No iPhone e iPad**, a leitura utiliza as funções integradas da Apple (Vision, PDFKit). Nada é enviado.
- **No Android**, o reconhecimento de texto do ML Kit está integrado na aplicação. O digitalizador de documentos e o leitor de códigos QR vêm dos serviços do Google Play. Estas bibliotecas da Google enviam à Google, de forma encriptada, informações técnicas de diagnóstico: modelo e versão do telemóvel, versão da aplicação, desempenho (tempo de processamento), códigos de erro e um identificador próprio de cada instalação. Não enviam as suas faturas, nem os textos lidos, nem os seus contactos. A Google trata estas informações segundo as suas próprias regras.

### 3.6 Lembretes

Os lembretes de pagamento e de entrega (Obraçamento Plus) são notificações programadas no seu telemóvel. Não passam por nenhum servidor. O telemóvel pede-lhe primeiro autorização para mostrar notificações.

### 3.7 Ligações da lista de compras

- Uma ligação guardada na lista de compras abre-se no seu navegador, apenas quando lhe toca.
- O site visitado vê a sua visita como qualquer outra visita. Aplica-se a política de privacidade desse site.
- Não recebemos nada. A aplicação não acrescenta nenhum código de rastreio à ligação.

### 3.8 Compras do Obraçamento Plus

- As compras são tratadas pela App Store (Apple) ou pelo Google Play, segundo as respetivas condições. Estas atuam como responsáveis por esses dados.
- A aplicação verifica no telemóvel, junto da loja, se o Plus está ativo.
- Não recebemos o seu nome, nem os seus contactos, nem o seu meio de pagamento. Vemos apenas totais de vendas fornecidos pela Apple e pela Google.

### 3.9 Página de convite e site

- A página de convite e o site da aplicação não contêm cookies, nem estatísticas, nem scripts externos. A página de convite não envia nada: a chave fica depois do «#».
- Como em qualquer site, o fornecedor de alojamento do site vê o endereço IP dos visitantes nos seus registos técnicos.
- Fornecedor de alojamento do site: GitHub Pages, serviço da GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, Estados Unidos.

### 3.10 Quando nos escreve

- **Dados.** O seu endereço de e-mail, a sua mensagem e o que decidir anexar.
- **Finalidade.** Responder-lhe.
- **Fundamento jurídico.** O nosso interesse legítimo em responder às perguntas (artigo 6.º, n.º 1, alínea f), do RGPD), ou a execução do contrato se a mensagem disser respeito à sua compra.
- **Duração.** No máximo 2 anos e 3 meses após a última troca de mensagens. Fazemos esta triagem nós próprios uma vez por trimestre: as conversas cuja última mensagem tenha mais de 2 anos são então eliminadas, incluindo da pasta de itens eliminados. Não existe eliminação automática.
- **Prestador de serviços de correio eletrónico.** Microsoft (serviço Outlook.com), que recebe os e-mails enviados para o endereço de assistência.

Conselho: não envie faturas nem dados pessoais que não sejam úteis para a sua pergunta.

### 3.11 Estatísticas das lojas

A Apple e a Google podem fornecer ao programador números globais e anónimos: número de transferências, países, relatórios de falhas. Isto depende das definições de partilha do seu telemóvel. Pode alterá-las nas definições de privacidade do seu telemóvel.

### 3.12 Pedido de avaliação

A aplicação pode propor-lhe que a avalie, através do sistema oficial da App Store (Apple) ou do Google Play. A sua classificação e a sua avaliação são tratadas pela loja, segundo as suas próprias regras. A aplicação não as recebe.

## 4. Quadro-resumo

| Tratamento | Dados | Fundamento jurídico | Duração | Quem tem acesso |
|---|---|---|---|---|
| Utilização da aplicação | o que regista | — (fica no seu telemóvel) | até à eliminação | apenas o utilizador |
| Cópia de segurança iCloud ou Google | cópia dos seus dados | — (a sua própria conta) | segundo as suas definições | a sua Conta Apple ou Conta Google |
| Partilha a dois | dados encriptados, números gerados aleatoriamente, endereço IP | contrato (6.º, n.º 1, b)) | ver § 3.3 | o seu cônjuge; Supabase (sem conseguir ler) |
| Estatísticas anónimas | resumo de utilização, endereço IP | consentimento (6.º, n.º 1, a)) | ver § 3.4 | o editor; Supabase |
| Diagnósticos ML Kit (Android) | informações técnicas | interesse legítimo (6.º, n.º 1, f)) | segundo a Google | Google |
| Compras Plus | dados de compra | contrato, na Apple ou na Google | segundo a Apple ou a Google | Apple ou Google |
| Mensagens para a assistência | e-mail, mensagem | interesse legítimo (6.º, n.º 1, f)) | no máximo 2 anos e 3 meses após a última troca de mensagens (triagem manual trimestral) | o editor; prestador de serviços de correio eletrónico |

## 5. Prestadores de serviços e destinatários

| Prestador | Função | Local |
|---|---|---|
| Supabase Pte. Ltd (Singapura) | subcontratante: alojamento do servidor de partilha e das estatísticas | União Europeia (Frankfurt, Alemanha) |
| Apple | loja, pagamentos, iCloud; responsável pelos seus próprios tratamentos | segundo a Apple |
| Google | loja, pagamentos, cópia de segurança Google, ML Kit; responsável pelos seus próprios tratamentos | segundo a Google |
| GitHub, Inc. (GitHub Pages) | alojamento do site e da página de convite | Estados Unidos |
| Microsoft (Outlook.com) | receção dos e-mails de assistência | segundo a Microsoft |

- A Supabase recorre aos seus próprios prestadores técnicos, por exemplo para a infraestrutura e a proteção da rede. Estes estão enquadrados pelo acordo de tratamento de dados da Supabase.
- Não transmitimos os seus dados a mais ninguém, exceto se a lei nos obrigar.

## 6. Dados tratados fora do seu país

- Os dados do servidor são armazenados na União Europeia.
- A Supabase Pte. Ltd é uma empresa estabelecida em Singapura, fora da União Europeia. Continua a ser possível um acesso a partir de fora da União Europeia, por exemplo para suporte técnico. Esse acesso está enquadrado pelas cláusulas contratuais-tipo da Comissão Europeia, previstas no contrato da Supabase.
- Para o Reino Unido e a Suíça, estas cláusulas aplicam-se com os complementos previstos na respetiva lei.
- O site está alojado nos Estados Unidos pela GitHub (§ 3.9). Os e-mails de assistência são recebidos pela Microsoft (§ 3.10).
- **Canadá e Quebeque**: as suas informações podem ser tratadas fora do Canadá e fora do Quebeque, nomeadamente na União Europeia e nos Estados Unidos. Continuam protegidas pelas medidas aqui descritas.
- **Austrália e Nova Zelândia**: as suas informações podem ser tratadas fora do seu país, nomeadamente na União Europeia e nos Estados Unidos. Continuam protegidas pelas medidas aqui descritas.
- **Emirados Árabes Unidos e Catar**: os seus dados pessoais podem ser tratados fora do seu país, nomeadamente na União Europeia e nos Estados Unidos. Continuam protegidos pelas medidas aqui descritas.

## 7. Segurança

- Todas as ligações são encriptadas (HTTPS).
- A partilha a dois é encriptada ponto a ponto (chave de 256 bits, AES-256-GCM, chaves derivadas por HKDF-SHA256). A chave nunca é enviada para o servidor, que guarda apenas a impressão digital do token de acesso.
- No telemóvel, a chave de partilha é guardada no porta-chaves do iPhone ou protegida pelo Keystore do Android. Fica excluída das cópias de segurança Android.
- O servidor não expõe as suas tabelas. Só são permitidas algumas operações controladas.
- As estatísticas não contêm nenhum identificador.
- Não é feito nenhum envio a partir das versões de demonstração e de teste.

## 8. Os seus direitos

### Em todos os países

Pode, a qualquer momento:
- eliminar uma obra na aplicação ou desinstalar a aplicação;
- eliminar as suas cópias de segurança a partir da sua Conta Apple ou Conta Google;
- parar a partilha a dois: a cópia encriptada deste telemóvel é apagada do servidor;
- desativar as estatísticas anónimas: Mais › Privacidade;
- escrever-nos para discount421@outlook.fr para qualquer questão ou pedido.

**Um limite, com toda a honestidade.** Não temos conta, nem identificador, nem forma de associar as estatísticas ou uma partilha a uma pessoa. Por isso, não conseguimos encontrar as «suas» estatísticas para lhas mostrar ou apagar (artigo 11.º do RGPD). Para a partilha, a ferramenta mais segura é «Parar a partilha» na aplicação.

**Como exercer os seus direitos.**
- Escreva para discount421@outlook.fr ou para 9B rue Antoine Durafour, 42420 Lorette, France.
- É gratuito.
- Respondemos no prazo de um mês, de 30 dias no Quebeque, no Canadá e na Austrália, ou de 20 dias úteis na Nova Zelândia. Este prazo pode ser prorrogado nos casos previstos na lei; nesse caso, informamos.
- Podemos pedir-lhe uma informação para verificar a sua identidade, apenas se for necessário.

### União Europeia e Espaço Económico Europeu (RGPD)

Tem direito de acesso, de retificação, de apagamento, de limitação, de oposição e de portabilidade. Pode retirar o seu consentimento a qualquer momento.

Pode apresentar reclamação junto da autoridade de proteção de dados do seu país:

| País | Autoridade | Site |
|---|---|---|
| França | CNIL | cnil.fr |
| Bélgica | Autorité de protection des données | autoriteprotectiondonnees.be |
| Luxemburgo | CNPD | cnpd.public.lu |
| Espanha | AEPD | aepd.es |
| Portugal | CNPD | cnpd.pt |
| Alemanha | autoridade de proteção de dados do seu Land | bfdi.bund.de (lista das autoridades) |
| Áustria | Datenschutzbehörde | dsb.gv.at |
| Itália | Garante per la protezione dei dati personali | garanteprivacy.it |
| Países Baixos | Autoriteit Persoonsgegevens | autoriteitpersoonsgegevens.nl |
| Irlanda | Data Protection Commission | dataprotection.ie |

Uma vez que o editor está estabelecido em França, a CNIL é a sua autoridade principal.

### Suíça (nLPD)

Tem direito de acesso, de retificação, de apagamento e de oposição, bem como o direito de receber os seus dados. Autoridade: Préposé fédéral à la protection des données et à la transparence (PFPDT), edoeb.admin.ch.

### Reino Unido (UK GDPR)

Tem os mesmos direitos que na União Europeia. Autoridade: Information Commissioner's Office (ICO), ico.org.uk.

### Quebeque (Loi 25)

- Tem direito de acesso, de retificação e de retirada do consentimento. Pode também pedir para receber as suas informações num formato tecnológico estruturado e de uso corrente.
- Para qualquer pedido ou reclamação: o Responsável pela proteção das informações pessoais, através de discount421@outlook.fr.
- Pode também dirigir-se à Commission d'accès à l'information du Québec (CAI), cai.gouv.qc.ca.
- Privacidade por predefinição: as estatísticas estão desativadas enquanto não as aceitar.

### Resto do Canadá (LPRPDE)

Tem direito de acesso e de retificação, e pode retirar o seu consentimento. Autoridade: Commissariat à la protection de la vie privée du Canada, priv.gc.ca.

### Austrália (Privacy Act 1988)

Pode pedir o acesso às suas informações pessoais e a sua correção, e retirar o seu consentimento. Autoridade: Office of the Australian Information Commissioner (OAIC), oaic.gov.au.

### Nova Zelândia (Privacy Act 2020)

Pode pedir o acesso às suas informações pessoais e a sua correção, e retirar o seu consentimento. Autoridade: Office of the Privacy Commissioner, privacy.org.nz.

### Emirados Árabes Unidos (Decreto-Lei Federal n.º 45 de 2021)

Pode pedir o acesso aos seus dados pessoais, a sua correção ou o seu apagamento, e retirar o seu consentimento. Autoridade: UAE Data Office.

### Catar (Lei n.º 13 de 2016)

Pode pedir o acesso aos seus dados pessoais, a sua correção ou o seu apagamento, e retirar o seu consentimento. Autoridade: National Cyber Security Agency (NCSA), ncsa.gov.qa.

### Califórnia e outros estados dos Estados Unidos

- **Categorias recolhidas**: as descritas no § 3 (estatísticas anónimas, se as aceitar, dados técnicos de ligação, dados de partilha encriptados, e-mails de assistência).
- **Terceiros** que as podem receber: os prestadores do § 5.
- **Consultar ou corrigir as suas informações**: não há conta. Os seus dados de obra podem ser alterados diretamente na aplicação. Para o resto, escreva para discount421@outlook.fr.
- **Sinais «Do Not Track»**: a aplicação e o site não seguem os utilizadores ao longo do tempo nem de um site ou aplicação para outro. Por isso, funcionam da mesma forma, quer o seu navegador ou dispositivo envie ou não um sinal «Do Not Track».
- **Rastreio por terceiros**: nenhum terceiro está autorizado a recolher, através da aplicação ou do site, informações sobre a sua atividade online ao longo do tempo ou noutros serviços.
- **Venda e partilha**: não vendemos as suas informações e não as partilhamos para fins de publicidade direcionada.
- **Alterações**: informamos sobre as alterações desta política conforme indicado no § 10.
- Autoridade: Procurador-Geral da Califórnia (oag.ca.gov).

## 9. Crianças

A aplicação destina-se a adultos que gerem uma obra. Não foi concebida para crianças. Não recolhemos conscientemente quaisquer dados sobre elas.

## 10. Alterações desta política

- Podemos alterar esta política, por exemplo quando a aplicação muda.
- A data de entrada em vigor está indicada no topo da página.
- No caso de uma alteração importante, enviamos um aviso na aplicação antes de esta se aplicar.
- Se um novo tratamento exigir o seu consentimento, pedi-lo-emos primeiro.

## 11. Contacto

- Responsável pelo tratamento: o editor indicado no ponto 1.
- Questões sobre os seus dados: discount421@outlook.fr.
- Responsável pela proteção das informações pessoais: discount421@outlook.fr.

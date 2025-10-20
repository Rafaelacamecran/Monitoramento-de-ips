# Nome do projeto:
Monitoramento de ips

# Descrição:
É uma ferramenta simples e visual para simular um dashboard de monitoramento ideal para fins de demonstração, aprendizado ou para testar conceitos de monitoramento sem a necessidade de uma infraestrutura de rede real, a ferramenta é uma aplicação de desktop com interface gráfica (GUI) desenvolvida para simular o monitoramento em tempo real de uma lista de dispositivos de rede, ele lê os nomes, os IPs e o status de um arquivo de texto, atribuindo um status simulado ("UP", "DOWN" e em "EM USO") em intervalos regulares e exibe os resultados de forma clara e organizada, utilizando um sistema de cores para facilitar a identificação de alertas.
Além da visualização em tempo real, a ferramenta gera automaticamente um relatório em formato CSV e um arquivo de log detalhado com o histórico das operações.

# Como instalar:
O processo é bem simples terá 3 passos principais:
Instalar o Python (Caso você ainda não tenha).
Organizar os Arquivos do projeto na pasta correta.
Executar o Script.

Passo 1: Instalar o Python no Windows
Se você já tem Python instalado, pode pular para o Passo 2. Caso contrário, siga as instruções abaixo.
Baixe o Instalador: Acesse o site oficial do Python: https://www.python.org/downloads/
Clique no botão amarelo para baixar a versão mais recente para Windows.
Execute o Instalador: Abra o arquivo que você baixou.

MUITO IMPORTANTE: Na primeira tela do instalador, marque a caixa que diz "Add Python to PATH" ou "Adicionar Python ao PATH" na parte de baixo da janela. Isso é crucial para que o script funcione facilmente.

Depois de marcar a caixa, clique em "Install Now" ou "Instalar Agora".
Verifique a Instalação: Após a instalação terminar, abra o "Prompt de Comando".
Para isso, pressione a tecla Windows + R, digite cmd e pressione Enter.
Na tela preta que aparecer, digite o comando abaixo e pressione Enter: python --version
Se a instalação deu certo, ele mostrará a versão do Python que você instalou (ex: Python 3.12.5).
Se aparecer um erro, refaça o passo 2 e garanta que a opção "Add to PATH" foi marcada.

Passo 2: Organizar os Arquivos do Projeto
Agora que o Python está pronto, vamos organizar os arquivos do nosso simulador.
Crie a Pasta Principal: No seu computador, vá para o disco D:
Crie a estrutura de pastas exatamente como o script espera: D:\Meus projetos\monitoramento de ips
Crie o Arquivo do Script (monitor_ips.py): Dentro da pasta monitoramento de ips, crie um novo arquivo de texto.
Renomeie este arquivo para monitor_ips.py. (Cuidado para não ficar monitor_ips.py.txt).
Abra o arquivo com um editor de texto (como o Bloco de Notas) e cole o código Python completo que forneci anteriormente. Salve o arquivo.
Crie o Arquivo de IPs (ips.txt): Na mesma pasta, crie outro arquivo de texto chamado ips.txt.
Abra este arquivo e adicione seus dispositivos, um por linha, no formato NOME,IP.
Exemplo de conteúdo para ips.txt:
CD2650-WLC01,10.60.230.6
CD2650-WLC02,10.60.230.7
SW2650_CORE_Stack,10.60.230.1
FWCD2650-BENEVIDES-01,10.60.230.2
Sua pasta de projeto agora está completa. Os outros arquivos (relatorio.csv e log_em_tempo_real.log) serão criados automaticamente pelo script quando ele for executado.

Passo 3: Executar o Script
Existem duas maneiras de iniciar o programa.
Método 1: A Forma Mais Fácil (Duplo Clique)
Abra a pasta D:\Meus projetos\monitoramento de ips no seu explorador de arquivos.
Dê um duplo clique no arquivo monitor_ips.py.
Se tudo estiver correto, a janela do "Simulador de Monitoramento" deve aparecer na sua tela.

Método 2: A Forma Mais Confiável (Via Prompt de Comando)
Este método é melhor porque, se houver algum erro, a mensagem de erro ficará visível na tela preta.
Abra o Prompt de Comando (cmd).
Primeiro, mude para o disco D: digitando o comando e pressionando Enter
Agora, navegue para a pasta do projeto com o comando cd (change directory): cd "D:\Meus projetos\monitoramento de ips"
Finalmente, execute o script com o comando python: python monitor_ips.py
A janela do simulador será iniciada. Agora é só clicar em "Iniciar Monitoramento" para ver a mágica acontecer!

# Funcionalidades:
A interface gráfica Intuitiva: É uma janela simples com uma tabela de status e botões de "Iniciar" e "Parar Monitoramento", facilitando o uso, leitura de Arquivo Externo (ips.txt), a lista de dispositivos a serem monitorados é gerenciada externamente no arquivo ips.txt, permitindo que o usuário adicione, remova ou edite dispositivos sem precisar alterar o código-fonte.
Simulação de Status em Tempo Real: Foi programado que a cada poucos segundos, o script atualiza o status de todos os dispositivos, simulando o comportamento de uma ferramenta de monitoramento real.
Codificação por Cores: Verde (UP): Indica que o dispositivo está online e funcionando normalmente, Vermelho (DOWN): Alerta que o dispositivo está fora do ar ou sem conexão (status crítico) e Amarelo (EM USO): Indica um status informativo, como o dispositivo estar em uso ativo.
Geração de Relatório (relatorio.csv): A cada ciclo de verificação, o script gera um arquivo CSV com o status mais recente de todos os dispositivos, este arquivo pode ser facilmente aberto em planilhas como Excel ou Google Sheets para análise.
Geração de Log (log_em_tempo_real.log): Um arquivo de texto que registra de forma cronológica cada verificação de status realizada, incluindo alertas para dispositivos que ficam "DOWN", ideal para auditoria e histórico.
Processamento Inteligente de Dados: O script é projetado para ler o formato NOME,IP e STATUS do arquivo de entrada e é robusto o suficiente para ignorar automaticamente uma linha de cabeçalho, evitando que ela apareça como um dispositivo na tabela.

Funciona da seguinte forma:
Inicialização: Ao executar o script, a janela principal é exibida
Início do Monitoramento: O usuário clica no botão "Iniciar Monitoramento"
Criação da Thread: Uma tarefa em segundo plano (thread) é iniciada para não travar a interface
Loop de Monitoramento: Enquanto o monitoramento estiver ativo, o seguinte ciclo se repete a cada 5 segundos: A. O arquivo ips.txt é lido, B. A linha de cabeçalho (se houver) é ignorada, C. Para cada dispositivo na lista, o script extrai seu NOME, IP e o STATUS, D. Um status aleatório é atribuído ao dispositivo, E. A tabela na tela é limpa e preenchida com os novos dados, aplicando as cores correspondentes, F. Uma nova entrada é adicionada ao log_em_tempo_real.log e G. O arquivo relatorio.csv é atualizado com os dados mais recentes.
Fim do Monitoramento: Ao clicar em "Parar Monitoramento", o loop em segundo plano é interrompido, e as atualizações cessam.

# # Tecnologias usadas:
Linguagem Python


🌳 SylvanDB - Sistema de Inventário Florestal
O SylvanDB é uma solução Full Stack desenvolvida para simplificar o registro e monitoramento de dados biométricos de árvores. O sistema foca na coleta eficiente de dados em campo, permitindo o registro de múltiplos valores de CAP (Circunferência à Altura do Peito) para um mesmo espécime em uma estrutura de dados otimizada.

🚀 Funcionalidades
Cadastro Simplificado: Registro de espécie científica, nome popular e altura estimada.

Múltiplos CAPs por Árvore: Suporte dinâmico para adicionar até 20 medidas de CAP através de uma interface interativa com JavaScript.

Armazenamento Inteligente: Uso de serialização de strings para salvar listas de CAP em uma única coluna TEXT no MySQL, otimizando a performance de leitura.

Gestão de Dados (CRUD): Funções completas para listar, editar e excluir registros diretamente pela interface web.

🛠️ Tecnologias Utilizadas
Backend: Python 3.11 com framework Flask.

Banco de Dados: MySQL (gerenciado via conexão robusta com mysql-connector-python).

Frontend: HTML5, CSS3 e JavaScript (Manipulação de DOM para campos dinâmicos).

📋 Pré-requisitos
Antes de começar, você precisará ter instalado em sua máquina:

Python 3.x

Servidor MySQL (XAMPP, WAMP ou MySQL Installer)

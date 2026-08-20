# Amazon Tracker Bot 📦

Automação desenvolvida em **Python + Playwright** para auxiliar na verificação de pedidos no **Amazon Seller Central**, identificando pedidos que possuem ou não código de rastreamento.

> ⚠️ **Aviso:** este projeto é destinado a fins educacionais e de automação pessoal. O uso deve respeitar os termos, políticas e limites aplicáveis da Amazon.

---

## 📌 Sobre o projeto

O **Amazon Tracker Bot** foi desenvolvido para automatizar uma tarefa repetitiva do gerenciamento de pedidos: verificar quais pedidos possuem código de rastreamento disponível.

O bot utiliza o **Playwright** para controlar o navegador e pode se conectar a uma sessão existente do **Brave Browser** através do **Chrome DevTools Protocol (CDP)**.

A automação permite trabalhar com pedidos dentro de um período específico e analisar individualmente suas informações de envio.

---

## ⚙️ Funcionalidades

* 🔎 Verificação automática de pedidos.
* 📅 Utilização de período/data para limitar a busca.
* 📦 Identificação de pedidos com ou sem código de rastreamento.
* 🔗 Acesso às informações de envio através da opção **"Alterar envio"**.
* 🔄 Navegação automática entre os pedidos.
* 📊 Possibilidade de salvar resultados em arquivo CSV.
* 🌐 Utilização do Brave Browser.
* 🤖 Automação através do Playwright.
* 🔌 Conexão com uma sessão existente do navegador através de CDP.

---

## 🛠️ Tecnologias utilizadas

| Tecnologia    | Utilização                           |
| ------------- | ------------------------------------ |
| Python        | Linguagem principal                  |
| Playwright    | Automação do navegador               |
| Brave Browser | Navegador utilizado pela automação   |
| CDP           | Conexão entre o Python e o navegador |
| CSV           | Armazenamento dos resultados         |

---

## 📂 Estrutura do projeto

```text
AmazonTrackerBot/
│
├── main.py
├── requirements.txt
├── .gitignore
├── README.md
│
├── .venv/
│
└── ...
```

> A estrutura pode variar conforme a versão atual do projeto.

---

## 💻 Requisitos

Antes de executar o projeto, tenha instalado:

* **Python 3.10+**
* **Brave Browser**
* **Git**
* **Visual Studio Code** (opcional, mas recomendado)

Também é necessário possuir acesso ao ambiente do **Amazon Seller Central** utilizado pelo usuário.

---

## 🚀 Instalação

### 1. Clone o repositório

```bash
git clone https://github.com/SEU-USUARIO/AmazonTrackerBot.git
```

Entre na pasta:

```bash
cd AmazonTrackerBot
```

---

### 2. Crie um ambiente virtual

```bash
python -m venv .venv
```

Ative o ambiente virtual no Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

---

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

Caso o Playwright ainda não tenha os navegadores necessários instalados:

```bash
playwright install
```

---

## 🌐 Configuração do Brave

O projeto utiliza uma conexão através do **Chrome DevTools Protocol (CDP)**.

Isso permite que o Playwright se conecte a uma sessão já aberta do navegador em vez de iniciar uma nova sessão automaticamente.

O Brave precisa ser iniciado com uma porta de depuração remota disponível.

Exemplo:

```text
--remote-debugging-port=9222
```

A configuração exata depende da versão atual do projeto e do ambiente utilizado.

---

## ▶️ Executando o projeto

Com o ambiente virtual ativado:

```bash
python main.py
```

O bot realizará o processo de acordo com as configurações existentes no código.

Antes da execução, certifique-se de que:

* O Brave está aberto e configurado corretamente.
* A sessão necessária está autenticada.
* O Seller Central está acessível.
* O período de pedidos desejado está configurado.
* O ambiente virtual está ativado.

---

## 🔍 Como funciona

O fluxo básico da automação é:

```text
Iniciar o bot
      │
      ▼
Conectar ao Brave
      │
      ▼
Acessar os pedidos
      │
      ▼
Aplicar/usar o período selecionado
      │
      ▼
Localizar os pedidos
      │
      ▼
Verificar cada pedido
      │
      ▼
Acessar "Alterar envio"
      │
      ▼
Verificar código de rastreamento
      │
      ├── Rastreamento encontrado
      │
      └── "Em breve" / sem rastreamento
      │
      ▼
Registrar resultado
      │
      ▼
Salvar resultados
```

---

## 📊 Exemplo de resultado

O resultado pode ser armazenado em CSV para facilitar a análise:

```text
Pedido,Status,Rastreamento
123-1234567-1234567,Com rastreamento,ABC123456BR
123-7654321-7654321,Sem rastreamento,Em breve
```

---

## 🔐 Segurança

**Nunca envie informações sensíveis para o GitHub.**

O projeto pode trabalhar com informações relacionadas a pedidos e sessões autenticadas. Portanto, arquivos como os seguintes devem permanecer fora do repositório:

```text
.env
*.csv
*.log
cookies.json
storage_state.json
playwright/.auth/
.venv/
```

O arquivo `.gitignore` deve ser utilizado para impedir o envio acidental desses arquivos.

### Nunca publique:

* Senhas.
* Cookies de autenticação.
* Tokens.
* Dados de clientes.
* Sessões do navegador.
* Credenciais do Seller Central.
* Arquivos contendo informações privadas de pedidos.

---

## ⚠️ Limitações

Este projeto depende da estrutura atual das páginas utilizadas pela Amazon.

Alterações no Seller Central, como:

* mudanças de elementos;
* alterações de botões;
* mudanças de URLs;
* alterações no HTML;
* mudanças no processo de autenticação;

podem fazer com que partes da automação deixem de funcionar.

O projeto pode precisar de manutenção caso a interface utilizada pela automação seja alterada.

---

## 📚 Aprendizado

Este projeto foi desenvolvido como uma aplicação prática de conhecimentos relacionados a:

* Python;
* automação de tarefas;
* Playwright;
* desenvolvimento de bots;
* manipulação de páginas web;
* conexão via CDP;
* tratamento de erros;
* manipulação de arquivos CSV;
* Git e GitHub.

---

## 🗺️ Próximos passos

Possíveis melhorias para versões futuras:

* [ ] Melhorar o tratamento de erros.
* [ ] Criar uma interface gráfica.
* [ ] Melhorar o sistema de logs.
* [ ] Adicionar configurações externas.
* [ ] Melhorar o processamento dos pedidos.
* [ ] Gerar relatórios automaticamente.
* [ ] Adicionar filtros avançados.
* [ ] Criar uma rotina de execução automática.
* [ ] Melhorar a documentação.
* [ ] Adicionar testes automatizados.

---

## 👨‍💻 Autor

**Luiz Eduardo Oliveira Mendes**

Projeto desenvolvido para estudo e automação de processos relacionados ao gerenciamento de pedidos.

---

## 📄 Licença

Este projeto pode ser disponibilizado sob uma licença a ser definida pelo autor.

---

⭐ Se este projeto foi útil para você, considere deixar uma estrela no repositório.

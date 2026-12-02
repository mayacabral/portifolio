# Site Portfólio

Site pessoal de portfólio, desenvolvido com **Python** e **Django**, para apresentar meus projetos, minhas habilidades e formas de contato.

> 🚧 **Projeto em fase inicial.** Por enquanto existe apenas a estrutura base do Django (com o painel `/admin/`). Ao acessar `/`, ainda aparece a página padrão do Django. As seções planejadas estão listadas na seção **Roadmap**, mais abaixo.

## 🛠️ Tecnologias

- [Python 3.13](https://www.python.org/)
- [Django 6.1](https://www.djangoproject.com/)
- SQLite (banco de dados padrão em desenvolvimento)

## 🚀 Como rodar o projeto

### Pré-requisitos

- Python 3.13 (ou compatível com Django 6.1)
- Git

### Passo a passo

1. **Clone o repositório**

   ```bash
   git clone https://github.com/<seu-usuario>/site-portifolio.git
   cd site-portifolio
   ```

2. **Crie e ative um ambiente virtual**

   Windows (PowerShell):

   ```powershell
   python -m venv venv
   venv\Scripts\Activate.ps1
   ```

   Linux / macOS:

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Instale as dependências**

   ```bash
   pip install "django>=6.1,<6.2"
   ```

4. **Aplique as migrações do banco de dados**

   ```bash
   python manage.py migrate
   ```

5. **(Opcional) Crie um usuário para o painel administrativo**

   ```bash
   python manage.py createsuperuser
   ```

6. **Inicie o servidor de desenvolvimento**

   ```bash
   python manage.py runserver
   ```

   Acesse em: <http://127.0.0.1:8000/>
   Painel administrativo: <http://127.0.0.1:8000/admin/>

## 📁 Estrutura do projeto

```
site-portifolio/
├── manage.py          # Utilitário de linha de comando do Django
└── project/           # Configurações do projeto
    ├── __init__.py
    ├── settings.py    # Configurações gerais (apps, banco, static, etc.)
    ├── urls.py        # Rotas do site
    ├── asgi.py        # Ponto de entrada ASGI
    └── wsgi.py        # Ponto de entrada WSGI
```

## 🗺️ Roadmap

Seções e funcionalidades planejadas para o site:

- [ ] **Início** – página inicial com apresentação
- [ ] **Sobre mim** – resumo da minha trajetória
- [ ] **Projetos** – lista de projetos com descrição, tecnologias e links
- [ ] **Habilidades** – tecnologias e ferramentas que utilizo
- [ ] **Contato** – formulário e links para redes sociais
- [ ] Cadastro dos projetos pelo painel `/admin/`
- [ ] Layout responsivo (desktop e celular)
- [ ] Deploy em produção

## 📬 Contato

<!-- Preencha com seus dados antes de publicar -->

- GitHub: [@<seu-usuario>](https://github.com/<seu-usuario>)
- LinkedIn: <seu-linkedin>
- E-mail: <seu-email>

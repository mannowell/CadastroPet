# 🐾 CadastroPet — Sistema de Cadastro de Animais

![Django](https://img.shields.io/badge/Django-4.x-092E20?logo=django&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.x-7952B3?logo=bootstrap&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Ativo-brightgreen)

**CadastroPet** é um sistema de cadastro de animais desenvolvido com Django e Bootstrap. O projeto foi estruturado seguindo as melhores práticas de desenvolvimento, incluindo segurança com variáveis de ambiente e uma interface moderna e responsiva.

## 🛠️ Tecnologia

| Camada      | Tecnologia                                    |
|-------------|-----------------------------------------------|
| **Backend** | Python 3, Django                              |
| **Frontend**| HTML5, CSS3, JavaScript, Bootstrap 5          |
| **Banco**   | SQLite (padrão Django)                        |
| **Segurança**| `python-dotenv` para variáveis de ambiente   |

## 🚀 Funcionalidades

- **Cadastro de Animais** — Adicione novos animais informando nome e espécie.
- **Listagem Dinâmica** — Visualize todos os animais cadastrados em uma tabela moderna.
- **Edição** — Atualize as informações de animais já cadastrados.
- **Exclusão** — Remova registros do sistema com confirmação via modal.
- **Design Responsivo** — Interface limpa e moderna que se adapta a diferentes dispositivos.
- **Templates Reutilizáveis** — Base template com herança para maintainability.

## 📋 Pré-requisitos

- Python 3.10+
- pip (gerenciador de pacotes)
- Git

## 📦 Instalação e Configuração

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/mannowell/CadastroPet.git
   cd CadastroPet
   ```

2. **Crie e ative um ambiente virtual (recomendado):**
   ```bash
   python -m venv venv
   source venv/bin/activate   # Linux/macOS
   # venv\Scripts\activate    # Windows
   ```

3. **Instale as dependências:**
   ```bash
   pip install django python-dotenv
   ```

4. **Configure as variáveis de ambiente:**
   ```bash
   cp .env.example .env
   # Edite .env com sua SECRET_KEY e configurações de DEBUG
   ```

5. **Execute as migrações:**
   ```bash
   python manage.py migrate
   ```

6. **Crie um superusuário (opcional, para acessar o admin):**
   ```bash
   python manage.py createsuperuser
   ```

7. **Inicie o servidor:**
   ```bash
   python manage.py runserver
   ```

8. **Acesse:**
   Abra o navegador em `http://127.0.0.1:8000/`.

## 📁 Estrutura do Projeto

```
CadastroPet/
├── app/                          # Aplicação principal Django
│   ├── migrations/               # Migrações do banco de dados
│   │   └── 0001_initial.py       # Migração inicial do model Animal
│   ├── templates/animais/        # Templates HTML
│   │   ├── base.html             # Template base (navbar, includes)
│   │   ├── home.html             # Página inicial com listagem
│   │   ├── usuarios.html         # Página de cadastro/edição
│   │   └── edicao.html           # Página de edição
│   ├── admin.py                  # Configuração do Django Admin
│   ├── apps.py                   # Configuração da aplicação
│   ├── models.py                 # Model Animal (nome, espécie, etc.)
│   ├── tests.py                  # Testes da aplicação
│   └── views.py                  # Views (CRUD completo)
├── projeto/                      # Configurações do projeto Django
│   ├── settings.py               # Settings (DB, apps, middleware)
│   ├── urls.py                   # Rotas principais
│   ├── wsgi.py                   # Configuração WSGI
│   └── asgi.py                   # Configuração ASGI
├── manage.py                     # CLI do Django
├── .env.example                  # Exemplo de variáveis de ambiente
├── .gitignore
└── README.md
```

## 💻 Uso

- **Página inicial (`/`):** Lista todos os animais cadastrados com opções de editar e excluir.
- **Cadastrar animal:** Preencha o formulário com nome e espécie, clique em "Cadastrar".
- **Editar animal:** Clique em "Editar" na linha do animal, atualize os dados e salve.
- **Excluir animal:** Clique em "Excluir", confirme no modal de confirmação.
- **Admin Django (`/admin`):** Acesse com superusuário para gerenciamento avançado.

## 🤝 Contribuindo

Contribuições são bem-vindas! Siga os passos abaixo:

1. Faça um **fork** do projeto.
2. Crie uma **branch** para sua feature: `git checkout -b feature/minha-feature`
3. **Commit** suas alterações: `git commit -m 'feat: adiciona nova feature'`
4. **Push** para a branch: `git push origin feature/minha-feature`
5. Abra um **Pull Request**.

## 👨‍💻 Autor

**Wellison Oliveira (mannowell)**
GitHub: [mannowell](https://github.com/mannowell)

## 📄 Licença

Este projeto está sob a licença [MIT](LICENSE).

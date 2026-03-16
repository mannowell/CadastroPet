# 🐾 Catálogo de Animais - Django

Este é um sistema de cadastro de animais desenvolvido com Django e Bootstrap. O projeto foi refatorado para seguir as melhores práticas de desenvolvimento, incluindo segurança com variáveis de ambiente e uma interface moderna.

## 🚀 Funcionalidades

- **Cadastro de Animais**: Adicione novos animais informando nome e espécie.
- **Listagem Dinâmica**: Visualize todos os animais cadastrados em uma tabela moderna.
- **Edição**: Atualize as informações de animais já cadastrados.
- **Exclusão**: Remova registros do sistema com confirmação.
- **Design Responsivo**: Interface limpa e moderna que se adapta a diferentes dispositivos.

## 🛠️ Tecnologias Utilizadas

- **Backend**: Python 3 & Django
- **Frontend**: HTML5, CSS3, JavaScript & Bootstrap 5
- **Segurança**: Variables de ambiente (`python-dotenv`)
- **Database**: SQLite (padrão Django)

## 📦 Como Instalar e Rodar

1. **Clone o repositório**:
   ```bash
   git clone <url-do-repositorio>
   cd DJANGO
   ```

2. **Instale as dependências**:
   ```bash
   pip install django python-dotenv
   ```

3. **Configure as variáveis de ambiente**:
   - Copie o arquivo `.env.example` para `.env`.
   - Edite o arquivo `.env` com sua `SECRET_KEY` e configurações de `DEBUG`.

4. **Execute as migrações**:
   ```bash
   python manage.py migrate
   ```

5. **Inicie o servidor**:
   ```bash
   python manage.py runserver
   ```

6. **Acesse**:
   Abra o navegador em `http://127.0.0.1:8000/`.

## 📁 Estrutura do Projeto

- `app/`: Contém a lógica principal da aplicação (models, views, templates).
- `projeto/`: Configurações centrais do Django.
- `static/`: (Opcional) Arquivos estáticos adicionais.
- `templates/animais/`: Interfaces do sistema.

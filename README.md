# 🐾 CadastroPet — Sistema de Cadastro de Animais

Cadastro simples de animais (nome e espécie): cadastrar, listar, buscar, editar e excluir.
Tem duas formas de correr, com armazenamento diferente — escolha consciente:

| Modo | Onde corre | Onde ficam os dados |
|---|---|---|
| **Django** (original) | O seu computador/servidor (`manage.py runserver`) | SQLite (`db.sqlite3`) no servidor |
| **Web + PWA estática** (`public/`) | Hosting estático gratuito (ex.: Vercel) | **Só no dispositivo** (localStorage do navegador) |

> A versão web **não** fala com o Django: o backend Django + SQLite não corre em hosting
> estático gratuito, por isso a PWA guarda tudo localmente e diz isso na própria página.
> Limpar os dados do navegador apaga os registos dessa versão. Não há contas nem sincronização.
> Sem autenticação em nenhum dos modos: é um projeto de estudo/uso local, não exponha a
> versão Django à internet sem adicionar login.

## Django (local)

Pré-requisitos: Python 3.10+ e pip.

```bash
git clone https://github.com/mannowell/CadastroPet.git
cd CadastroPet
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env            # edite: SECRET_KEY própria e DEBUG=True
python manage.py migrate
python manage.py createsuperuser   # opcional, para /admin/
python manage.py runserver
```

Abra `http://127.0.0.1:8000/` — cadastro em `/`, lista em `/animais/`, admin em `/admin/`.
Sem `SECRET_KEY` e com `DEBUG=False`, o arranque falha com erro claro (de propósito).
Nunca commite o `.env` nem o `db.sqlite3` (ambos estão no `.gitignore`).

## Web + PWA (estática, instalável)

```bash
python3 scripts/generate-icons.py     # gera public/icons/*.png (não commitados)
python3 -m http.server -d public 8080 # ou qualquer servidor estático
```

Abra `http://127.0.0.1:8080/`. No telemóvel, depois de publicado num hosting HTTPS,
instale pelo navegador (iPhone/Safari: Partilhar → Adicionar ao ecrã principal).
O service worker guarda só o app shell; os animais ficam no localStorage.
Deploy na Vercel (plano gratuito): `vercel.json` já define build dos ícones e
`outputDirectory: public`.

## Testes

```bash
SECRET_KEY=teste DEBUG=True python manage.py test   # 12 testes Django
node --test tests/utils.test.mjs                    # 6 testes da lógica da PWA
```

## Estrutura

```
CadastroPet/
├── app/                  # app Django: models, views (CRUD validado), admin, testes
│   ├── migrations/       # 0001–0003
│   └── templates/animais/  # base, home (cadastro), usuarios (lista), edicao
├── projeto/              # settings (env), urls (incl. /admin/), wsgi/asgi
├── public/               # PWA estática: index.html, app.js, utils.js, sw.js, manifest
├── scripts/generate-icons.py
├── tests/utils.test.mjs
├── requirements.txt      # Django 5.2.20 + python-dotenv (versões testadas)
├── vercel.json
└── .env.example
```

## Autor

**Wellison Oliveira (mannowell)** — GitHub: [mannowell](https://github.com/mannowell)

## Licença

[MIT](LICENSE)

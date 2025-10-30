# Igreja Manager

Projeto Django para gerenciar membros, eventos e finanças da igreja.

Instruções rápidas para subir este projeto ao GitHub:

1. Crie um repositório no GitHub (pela UI ou usando a CLI `gh`).
2. Adicione o remote ao repositório local:

   ```powershell
   git remote add origin https://github.com/SEU_USUARIO/SEU_REPO.git
   git push -u origin main
   ```

3. Se usar HTTPS e seu Git exigir autenticação, crie um Personal Access Token (PAT) no GitHub e use-o como senha ao empurrar.

Comandos úteis locais (PowerShell):

```powershell
# criar virtualenv (opcional)
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt  # se houver

# iniciar repositório, adicionar e commitar
git init
git add -A
git branch -M main
git commit -m "Initial commit"
```

Se quiser, eu posso: criar o commit inicial localmente (já implementado aqui) e também ajudar a adicionar o remote e dar o push — me envie a URL do repositório GitHub ou autorize o uso do `gh`/SSH.

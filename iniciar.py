"""Inicialização local do painel."""
import threading
import webbrowser
import uvicorn
from backend import usuario, db

if __name__ == '__main__':
    c = db.conectar()
    if not c.execute('SELECT 1 FROM usuarios LIMIT 1').fetchone():
        print('Crie a senha LOCAL de daniella. Nunca use sua senha do tribunal.')
        usuario.main(['criar','daniella'])
    c.close()
    threading.Timer(2, webbrowser.open, ['http://127.0.0.1:8000/#processos']).start()
    uvicorn.run('backend.app:app',host='127.0.0.1',port=8000)

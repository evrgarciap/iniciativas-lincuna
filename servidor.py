import http.server
import json
import os

PUERTO = 8000
CARPETA = os.path.dirname(os.path.abspath(__file__))
ARCHIVO = os.path.join(CARPETA, 'datos', 'iniciativas.json')

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=CARPETA, **kwargs)

    def do_POST(self):
        if self.path != '/guardar':
            self.send_error(404)
            return
        largo = int(self.headers.get('Content-Length', 0))
        cuerpo = self.rfile.read(largo)
        try:
            datos = json.loads(cuerpo)
            with open(ARCHIVO, 'w', encoding='utf-8') as f:
                json.dump(datos, f, ensure_ascii=False, indent=2)
            respuesta = {'ok': True}
        except Exception as e:
            respuesta = {'ok': False, 'error': str(e)}
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(respuesta).encode('utf-8'))

if __name__ == '__main__':
    print(f'Abre http://localhost:{PUERTO}/editar.html')
    http.server.ThreadingHTTPServer(('localhost', PUERTO), Handler).serve_forever()
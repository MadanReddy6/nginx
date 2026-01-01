from http.server import BaseHTTPRequestHandler, HTTPServer
import time

class SlowHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith('/slow'):
            # Sleep longer than nginx default timeout to trigger gateway timeout
            time.sleep(5)
            self.send_response(200)
            self.send_header('Content-Type', 'text/plain; charset=utf-8')
            self.end_headers()
            self.wfile.write(b'Slow response completed\n')
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, format, *args):
        # simple logging
        print("%s - - [%s] %s" % (self.client_address[0], self.log_date_time_string(), format%args))

def run():
    addr = ('127.0.0.1', 8000)
    server = HTTPServer(addr, SlowHandler)
    print(f'Serving slow API on http://{addr[0]}:{addr[1]}/slow')
    server.serve_forever()

if __name__ == '__main__':
    run()

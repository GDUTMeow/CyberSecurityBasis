import http.server
import ssl

server_address = ("0.0.0.0", 4443)
httpd = http.server.HTTPServer(server_address, http.server.SimpleHTTPRequestHandler)

context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain(
    certfile="3124004333.crt",
    keyfile="3124004333.key",
    password="3124004333",
)
httpd.socket = context.wrap_socket(httpd.socket, server_side=True)

httpd.serve_forever()
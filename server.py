#!/usr/bin/env python3
import http.server
import socketserver
import os
from urllib.parse import urlparse

class CustomHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Add cache control headers as specified in firebase.json
        path = urlparse(self.path).path
        
        if path.endswith('.css') or path.endswith('.js') or path.endswith('.html'):
            self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        elif path.endswith('/sw.js') or path == '/sw.js':
            self.send_header('Cache-Control', 'no-cache')
        
        # Add CORS headers to allow all hosts (required for Replit proxy)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        
        super().end_headers()

    def guess_type(self, path):
        # Handle special MIME types for PWA
        path_str = str(path)
        if path_str.endswith('.json'):
            return 'application/json'
        elif path_str.endswith('.avif'):
            return 'image/avif'
        # Fall back to default behavior
        return super().guess_type(path)

if __name__ == "__main__":
    PORT = 5000
    HOST = "0.0.0.0"
    
    # Change to the directory containing the web files
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    
    # Allow address reuse to prevent "Address already in use" errors
    class ReusableTCPServer(socketserver.TCPServer):
        allow_reuse_address = True
    
    with ReusableTCPServer((HOST, PORT), CustomHTTPRequestHandler) as httpd:
        print(f"Server running at http://{HOST}:{PORT}/")
        print("Serving static files with PWA support...")
        httpd.serve_forever()
import asyncio

async def handle_client(reader, writer):
    peer = writer.get_extra_info('peername')
    print(f"--- [SMTP MOCK] Conexión recibida desde {peer} ---")
    writer.write(b"220 Mock SMTP Server Ready\r\n")
    await writer.drain()
    
    while True:
        data = await reader.readline()
        if not data:
            break
        line = data.decode().strip()
        print(f"SMTP RECV: {line}")
        
        if line.upper() == "QUIT":
            writer.write(b"221 Bye\r\n")
            await writer.drain()
            break
        elif line.upper().startswith("HELO") or line.upper().startswith("EHLO"):
            writer.write(b"250-MockServer\r\n250 OK\r\n")
        elif line.upper().startswith("MAIL FROM") or line.upper().startswith("RCPT TO"):
            writer.write(b"250 OK\r\n")
        elif line.upper() == "DATA":
            writer.write(b"354 End data with <CR><LF>.<CR><LF>\r\n")
        elif line == ".":
            writer.write(b"250 OK: Message accepted for delivery\r\n")
        else:
            writer.write(b"250 OK\r\n")
        await writer.drain()
        
    writer.close()

async def main():
    server = await asyncio.start_server(handle_client, '127.0.0.1', 1025)
    print("--- [SMTP MOCK] Servidor SMTP escuchando en 127.0.0.1:1025 ---")
    async with server:
        await server.serve_forever()

if __name__ == '__main__':
    asyncio.run(main())
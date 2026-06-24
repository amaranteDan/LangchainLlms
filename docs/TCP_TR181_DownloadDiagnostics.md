### **Funcionamento do Protocolo TCP e TR-181 DownloadDiagnostics**

**O que é o TCP?**

TCP (Transmission Control Protocol) é um protocolo da camada de transporte (camada 4 do modelo OSI)

utilizado para comunicação confiável entre dispositivos em redes IP. Ele é orientado à conexão, garante a

entrega correta e ordenada dos dados e é amplamente utilizado em protocolos como HTTP, FTP e SMTP.

**3-Way Handshake (Estabelecimento da Conexão)**

1. Cliente envia SYN ao servidor

2. Servidor responde com SYN-ACK

3. Cliente responde com ACK

Conexão TCP estabelecida após esses três passos. No TR-181:

- TCPOpenRequestTime = envio do SYN

- TCPOpenResponseTime = recebimento do SYN-ACK

**Transmissão e Finalização**

Após a conexão:

- Dados são enviados com confirmação (ACK)

- TCP garante entrega e reenvia dados perdidos

- Conexão é encerrada com troca de FIN e ACK de ambos os lados

**No contexto do TR-181 DownloadDiagnostics**

Ao executar DownloadDiagnostics:

- CPE resolve o domínio do URL

- Inicia o handshake TCP com o servidor

- Registra tempos TCPOpenRequestTime e TCPOpenResponseTime

- Se falhar, estes ficam (1,1,1,0,0,0.0) e estado vai para Error_InitConnectionFailed

- Se sucesso, começa o download e coleta métricas como throughput e bytes recebidos

**Resumo Visual - 3-Way Handshake**

Cliente                  Servidor

|------ SYN --------->|

|<----- SYN-ACK ------|

|------ ACK --------->|

Conexão estabelecida

**TCP vs UDP**



### **Funcionamento do Protocolo TCP e TR-181 DownloadDiagnostics**

TCP: Confiável, orientado à conexão, mais lento, usado para HTTP, FTP, etc.

UDP: Não confiável, sem conexão, mais rápido, usado para VoIP, vídeo, etc.


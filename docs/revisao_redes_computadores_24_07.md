# Manual de Fundamentos de Redes de Computadores

### Grok

### Julho de 2025

## **Contents**

**1**

**Introdução** **aos** **Fundamentos** **de** **Redes** **de** **Computadores**

**2**

1.1

Tipos de Redes . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

2

1.2

Modelo TCP/IP . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

2

**2**

**Cabeçalhos** **de** **Protocolos**

**2**

2.1

Cabeçalho TCP . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

2

2.2

Cabeçalho UDP . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

3

2.3

Cabeçalho IP . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

3

2.4

Cabeçalho Ethernet . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

3

**3**

**Requisição** **TCP/IP**

**3**

**4**

**Endereço** **IP:** **Classes,** **Público** **e** **Privado**

**4**

4.1

Classes de Endereços . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

4

4.2

Endereços Públicos e Privados . . . . . . . . . . . . . . . . . . . . . . . . .

4

**5**

**Subnetting**

**4**

5.1

Passo a Passo . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

4

5.2

Exemplo . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

4

**6**

**DHCP** **e** **DNS**

**5**

6.1

DHCP . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

5

6.2

DNS . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

5

**7**

**IPv6**

**5**

7.1

Características

. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

5

**8**

**Cálculo** **para** **Endereçamento** **de** **Redes**

**6**

8.1

Exemplo . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .

6

**9**

**Conclusão**

**6**

1



## **1**

## **Introdução** **aos** **Fundamentos** **de** **Redes** **de** **Com-**

## **putadores**

Redes de computadores são sistemas que conectam dispositivos para compartilhar re-

cursos, como dados, impressoras e acesso à internet. Elas são organizadas em camadas,

geralmente seguindo o modelo OSI ou TCP/IP. Este manual aborda conceitos funda-

mentais, incluindo cabeçalhos de protocolos, endereçamento IP, subnetting, DHCP, DNS,

IPv6 e cálculos de endereçamento.

### **1.1**

### **Tipos** **de** **Redes**

• **LAN** **(Local** **Area** **Network)** : Rede local, como em uma casa ou escritório.

• **WAN** **(Wide** **Area** **Network)** : Rede de longa distância, como a internet.

• **MAN** **(Metropolitan** **Area** **Network)** : Rede em escala de cidade.

### **1.2**

### **Modelo** **TCP/IP**

O modelo TCP/IP organiza a comunicação em 4 camadas:

1. **Aplicação** : Protocolos como HTTP, FTP, DNS.

2. **Transporte** : TCP e UDP.

3. **Internet** : IP, ICMP.

4. **Acesso** **à** **Rede** : Ethernet, Wi-Fi.

## **2**

## **Cabeçalhos** **de** **Protocolos**

Os cabeçalhos contêm informações essenciais para a comunicação em redes. Abaixo estão

os formatos dos cabeçalhos TCP, UDP, IP e Ethernet.

### **2.1**

### **Cabeçalho** **TCP**

O protocolo TCP (Transmission Control Protocol) é orientado à conexão e conﬁável. Seu

cabeçalho tem no mínimo 20 bytes:

• **Porta** **de** **Origem** (16 bits): Identiﬁca a porta do remetente.

• **Porta** **de** **Destino** (16 bits): Identiﬁca a porta do destinatário.

• **Número** **de** **Sequência** (32 bits): Ordem dos dados.

• **Número** **de** **Conﬁrmação** (32 bits): Conﬁrma recebimento.

• **Flags** (8 bits): SYN, ACK, FIN, etc.

• **Janela** (16 bits): Tamanho do buﬀer de recebimento.

Exemplo de uso: Uma conexão HTTP usa TCP na porta 80.

2



### **2.2**

### **Cabeçalho** **UDP**

O UDP (User Datagram Protocol) é não conﬁável e sem conexão, com um cabeçalho de

8 bytes:

• **Porta** **de** **Origem** (16 bits).

• **Porta** **de** **Destino** (16 bits).

• **Comprimento** (16 bits): Tamanho do datagrama.

• **Checksum** (16 bits): Veriﬁcação de erros.

Exemplo: Streaming de vídeo usa UDP para baixa latência.

### **2.3**

### **Cabeçalho** **IP**

O protocolo IP (Internet Protocol) gerencia o endereçamento e roteamento. O cabeçalho

IPv4 tem 20 bytes:

• **Versão** (4 bits): 4 para IPv4.

• **Endereço** **de** **Origem** (32 bits).

• **Endereço** **de** **Destino** (32 bits).

• **TTL** (Time to Live, 8 bits): Limite de saltos.

Exemplo: Um pacote IP roteia dados entre 192.168.1.1 e 8.8.8.8.

### **2.4**

### **Cabeçalho** **Ethernet**

O Ethernet opera na camada de enlace, com um cabeçalho de 14 bytes:

• **MAC** **de** **Destino** (48 bits).

• **MAC** **de** **Origem** (48 bits).

• **Tipo** (16 bits): Indica o protocolo (ex.: 0x0800 para IP).

Exemplo: Um quadro Ethernet transporta um pacote IP em uma LAN.

## **3**

## **Requisição** **TCP/IP**

Uma requisição TCP/IP envolve o estabelecimento de uma conexão, envio de dados e

encerramento. O processo mais comum é o **three-way** **handshake** :

1. **SYN** : O cliente envia um pacote com a ﬂag SYN.

2. **SYN-ACK** : O servidor responde com SYN e ACK.

3. **ACK** : O cliente conﬁrma com ACK.

Exemplo: Ao acessar um site, o navegador inicia um three-way handshake com o servidor

web na porta 80 ou 443 (HTTPS).

3



## **4**

## **Endereço** **IP:** **Classes,** **Público** **e** **Privado**

Um endereço IP identiﬁca dispositivos em uma rede. No IPv4, é um número de 32 bits

(ex.: 192.168.1.1).

### **4.1**

### **Classes** **de** **Endereços**

As classes dividem os endereços IPv4:

• **Classe** **A** : 0.0.0.0 a 127.255.255.255 (máscara padrão: 255.0.0.0).

• **Classe** **B** : 128.0.0.0 a 191.255.255.255 (máscara padrão: 255.255.0.0).

• **Classe** **C** : 192.0.0.0 a 223.255.255.255 (máscara padrão: 255.255.255.0).

• **Classe** **D** : Multicast (224.0.0.0 a 239.255.255.255).

• **Classe** **E** : Reservado (240.0.0.0 a 255.255.255.255).

### **4.2**

### **Endereços** **Públicos** **e** **Privados**

• **Públicos** : Únicos globalmente, atribuídos pela IANA (ex.: 8.8.8.8).

• **Privados** : Usados em redes locais, não roteáveis na internet:

**–** 10.0.0.0 a 10.255.255.255.

**–** 172.16.0.0 a 172.31.255.255.

**–** 192.168.0.0 a 192.168.255.255.

Exemplo: Um roteador doméstico usa 192.168.1.1 (privado), enquanto 8.8.8.8 (público) é

o DNS do Google.

## **5**

## **Subnetting**

Subnetting divide uma rede maior em sub-redes menores, otimizando o uso de endereços

IP.

### **5.1**

### **Passo** **a** **Passo**

1. Identiﬁque a rede e a máscara (ex.: 192.168.1.0/24).

2. Determine o número de sub-redes necessárias.

3. Ajuste a máscara para acomodar as sub-redes (ex.: /26 para 4 sub-redes).

4. Calcule os intervalos de endereços.

### **5.2**

### **Exemplo**

Para 192.168.1.0/24 com 4 sub-redes:

• Nova máscara: /26 (255.255.255.192).

• Cada sub-rede tem 64 endereços (2 host bits: 2 = 64).

4



• Intervalos:

**–** Sub-rede 1: 192.168.1.0 a 192.168.1.63.

**–** Sub-rede 2: 192.168.1.64 a 192.168.1.127.

**–** Sub-rede 3: 192.168.1.128 a 192.168.1.191.

**–** Sub-rede 4: 192.168.1.192 a 192.168.1.255.

## **6**

## **DHCP** **e** **DNS**

### **6.1**

### **DHCP**

O DHCP (Dynamic Host Conﬁguration Protocol) atribui endereços IP automaticamente.

• **Processo** **DORA** :

**–** **Discover** : Cliente envia solicitação.

**–** **Oﬀer** : Servidor oferece um IP.

**–** **Request** : Cliente solicita o IP.

**–** **Acknowledge** : Servidor conﬁrma.

Exemplo: Um dispositivo em uma LAN recebe 192.168.1.100 via DHCP.

### **6.2**

### **DNS**

O DNS (Domain Name System) traduz nomes de domínio (ex.: google.com) em endereços

IP.

• **Resolução** : Cliente consulta o servidor DNS, que retorna o IP.

Exemplo: Digitar "google.com" resolve para 142.250.190.78.

## **7**

## **IPv6**

O IPv6 usa endereços de 128 bits (ex.: 2001:0db8:85a3:0000:0000:8a2e:0370:7334) para

suportar mais dispositivos.

### **7.1**

### **Características**

• Endereços de 128 bits, escritos em hexadecimal.

• Suporta 2źš endereços.

• Cabeçalho simpliﬁcado, sem checksum.

Exemplo: Um endereço IPv6 pode ser abreviado como 2001:db8::8a2e:370:7334.

5



## **8**

## **Cálculo** **para** **Endereçamento** **de** **Redes**

Para calcular endereços em uma rede:

1. **Identiﬁque** **a** **máscara** : Ex.: /24 (255.255.255.0).

2. **Calcule** **hosts** : 2şš - 2, onde n é o número de bits da máscara.

3. **Determine** **sub-redes** : 2, onde m é o número de bits adicionais na máscara.

### **8.1**

### **Exemplo**

Para 192.168.1.0/26:

• Bits de host: 32 - 26 = 6.

• Total de endereços: 2 = 64.

• Endereços utilizáveis: 64 - 2 = 62.

• Sub-redes (de /24 a /26): 2š = 4 sub-redes.

## **9**

## **Conclusão**

Este manual cobre os fundamentos de redes de computadores, incluindo cabeçalhos, requi-

sições TCP/IP, endereçamento, subnetting, DHCP, DNS, IPv6 e cálculos. Esses conceitos

são essenciais para conﬁgurar e gerenciar redes eﬁcientes.

6


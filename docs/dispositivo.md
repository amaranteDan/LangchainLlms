# Integração de Dispositivos -- Plataforma Axiros (OSIPTEL)

**Versão:** 2.0\
**Data da última atualização:** 21 de julho de 2025

------------------------------------------------------------------------

## 📄 Descrição

Este documento descreve o processo completo para **integração de
dispositivos na plataforma Axiros**, incluindo:

-   Verificações iniciais
-   Apontamento de dispositivos
-   Monitoramento
-   Configuração de modelos
-   Atualização de inventário
-   Validação com Ansible
-   Publicação das alterações

As imagens (`image1.png` até `image34.png`) devem ser inseridas nos
locais indicados para ilustrar cada etapa.

------------------------------------------------------------------------

# 📚 Sumário

1.  Pré-requisitos\
2.  Verificação Inicial de Dispositivos\
3.  Apontamento dos Dispositivos\
4.  Monitoramento de Dispositivos Não Integrados
    -   4.1 Logs Relevantes\
5.  Lista de Servidores
    -   5.1 Jumpserver\
    -   5.2 Dev Station\
    -   5.3 Dev Homologation\
    -   5.4 Servidores de Produção\
6.  Configuração de Modelos de Dispositivos\
7.  Atualização do Inventário
    -   7.1 Adição de Cenários\
8.  Validação Local com Ansible\
9.  Commit das Alterações\
10. Reinicialização dos Servidores\
11. Observações Finais\
12. Apêndice -- Imagens Adicionais

------------------------------------------------------------------------

# 1️⃣ Pré-requisitos

Antes de iniciar a integração:

-   Possuir acesso à Wiki da Axiros\
    https://wiki.axiros.com/login.action?logout=true

-   Ter credenciais para acesso aos servidores:

    -   Jumpserver\
    -   Dev Station\
    -   Dev Homologation\
    -   Produção

-   As imagens (`image1.png` até `image34.png`) devem estar organizadas.

📷 **Imagem de referência:**\
Inserir `image16.png` mostrando a tela de login do Confluence da Axiros.

------------------------------------------------------------------------

# 2️⃣ Verificação Inicial de Dispositivos

Antes de iniciar a integração, verifique a lista de dispositivos e seus
respectivos IPs.

Documentação de URLs ACS por operadora:

https://wiki.axiros.com/spaces/OMS/pages/311456029/ACS+URLs+for+Fixed+Network

📷 **Imagem de referência:**\
Inserir `image1.png` mostrando a lista de dispositivos.

------------------------------------------------------------------------

# 3️⃣ Apontamento dos Dispositivos

Após a configuração das URLs pela operadora, confirme se os dispositivos
iniciaram comunicação com a plataforma.

A verificação pode ser feita através de consulta no **MongoDB**.

📷 **Imagem de referência:**\
Inserir `image2.png` mostrando o resultado da consulta.

------------------------------------------------------------------------

# 4️⃣ Monitoramento de Dispositivos Não Integrados

Caso os dispositivos estejam reportando mas ainda não estejam
integrados, monitore os logs no servidor:

    SP2SRVSQP003.dc01.ctech.local

Diretório de logs:

    /var/log/axtract

### Comando de monitoramento

``` bash
tail -f /var/log/axtract/axtract_default.log | grep --line-buffered -i --color=always "8AC2D554G211646"
```

📷 **Imagem de referência:**\
Inserir `image3.png` com exemplo de monitoramento.

------------------------------------------------------------------------

# 4.1 Logs Relevantes

Logs utilizados para diagnóstico:

    /var/log/axtract/axtract_collectors-tr143-diagnostics.log

------------------------------------------------------------------------

# 5️⃣ Lista de Servidores

## 5.1 Jumpserver

**Função:** ponto de acesso inicial para administração.

📷 Inserir `image5.png`.

------------------------------------------------------------------------

## 5.2 Dev Station

Servidor:

    SP2SRVSQP004.dc01.ctech.local

Diretórios importantes:

    /opt/axtract-homol
    /opt/axtract-ansible/contrib-project/tools

Função: execução de playbooks Ansible.

📷 Inserir `image6.png`.

------------------------------------------------------------------------

## 5.3 Dev Homologation

Servidor:

    SP2SRVSQP003.dc01.ctech.local

Chroot:

    /opt/axtract-homol

Arquivo de configuração:

    homol-measurement-tr143-collector

Playbooks:

    /opt/axtract-ansible/contrib-project/tools/ansible/

📷 Inserir `image7.png`.

------------------------------------------------------------------------

## 5.4 Servidores de Produção

    SP2SRVSQP008.dc01.ctech.local
    SP2SRVSQP009.dc01.ctech.local

Chroot:

    /opt/axtract-fe

📷 Inserir `image8.png`.

------------------------------------------------------------------------

# 6️⃣ Configuração de Modelos de Dispositivos

A configuração de equipamentos ocorre nos diretórios de **modelos de
dispositivos**.

Exemplo: modelo **Huawei**.

📷 Inserir `image9.png` mostrando o diretório e parâmetros.

------------------------------------------------------------------------

# 7️⃣ Atualização do Inventário

1.  Acessar o servidor

```{=html}
<!-- -->
```
    SP2SRVSQP004.dc01.ctech.local

2.  Navegar até:

```{=html}
<!-- -->
```
    /opt/axtract/contrib-project/tools/ansible/inventory

3.  Verificar branch:

```{=html}
<!-- -->
```
    homologation

4.  Editar:

```{=html}
<!-- -->
```
    homol-measurement-tr143-collector.j2

Adicionar os dispositivos utilizando o proxy:

    rqual-acs

📷 Inserir `image10.png`.

------------------------------------------------------------------------

## 7.1 Adição de Cenários

Editar:

    scenarios_measurement_coll.j2

📷 Inserir `image11.png`.

------------------------------------------------------------------------

# 8️⃣ Validação Local com Ansible

No servidor `SP2SRVSQP004` executar:

``` bash
ansible-playbook <nome_do_playbook>
```

Verificar se não há falhas na execução.

📷 Inserir `image12.png`.

------------------------------------------------------------------------

# 9️⃣ Commit das Alterações

Verificar mudanças:

``` bash
git status
```

📷 Inserir `image13.png`.

Enviar alterações seguindo o procedimento:

https://wiki.axiros.com/spaces/OMS/pages/332672621/Training+Sessions

📷 Inserir `image14.png`.

------------------------------------------------------------------------

# 🔟 Reinicialização dos Servidores

Reiniciar:

    SP2SRVSQP008.dc01.ctech.local
    SP2SRVSQP009.dc01.ctech.local

📷 Inserir `image15.png`.

------------------------------------------------------------------------

# 1️⃣1️⃣ Observações Finais

-   Inserir todas as imagens (`image1.png` até `image34.png`) nos pontos
    indicados.
-   Isso facilita o entendimento visual do processo.
-   Para mais detalhes consultar:

https://wiki.axiros.com/spaces/OMS/pages/332672621/Training+Sessions

------------------------------------------------------------------------

# 1️⃣2️⃣ Apêndice -- Imagens Adicionais

Imagens que podem ser usadas como referência complementar:

    image17.png
    image18.png
    ...
    image34.png

Podem ser inseridas conforme necessário no documento.

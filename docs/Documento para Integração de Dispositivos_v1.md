# Integração de Dispositivos -- Plataforma Axiros (OSIPTEL)

**Versão:** 1.0\
**Data:** 2026\
**Documento:** Guia Operacional de Integração de Dispositivos

------------------------------------------------------------------------

## 📄 Descrição

Este documento descreve o processo padrão para **integração de
dispositivos na plataforma Axiros (ACS)** utilizada no projeto
**OSIPTEL**.

O fluxo inclui:

-   Verificação inicial de dispositivos
-   Validação de conectividade
-   Monitoramento de logs
-   Inclusão no inventário Ansible
-   Validação das alterações
-   Deploy em ambiente de laboratório e produção

Este guia serve como **procedimento operacional para engenheiros e
analistas responsáveis pela integração de novos equipamentos**.

------------------------------------------------------------------------

# 📚 Sumário

1.  Verificação Inicial\
2.  Consulta à Wiki da Axiros\
3.  Verificação de Reporte via MongoDB\
4.  Monitoramento de Dispositivos Não Integrados\
5.  Estrutura de Servidores\
6.  Identificação de Problemas via Logs\
7.  Configuração de Modelos de Dispositivos\
8.  Inclusão no Inventário Ansible\
9.  Adição de Cenários de Teste\
10. Validação Local\
11. Commit e Envio ao Laboratório\
12. Finalização e Reinicialização

------------------------------------------------------------------------

# 1️⃣ Verificação Inicial

Antes de iniciar o processo de integração:

-   Consulte a **lista de dispositivos**
-   Valide os **endereços IP**
-   Confirme o **modelo do equipamento**
-   Verifique se o dispositivo já está configurado para comunicação com
    o ACS

------------------------------------------------------------------------

# 2️⃣ Consulta à Wiki da Axiros

A documentação oficial da plataforma Axiros deve ser consultada para
obter informações atualizadas.

### Acesso à Wiki

https://wiki.axiros.com/login.action?logout=true

### URLs ACS por Operadora

https://wiki.axiros.com/spaces/OMS/pages/311456029/ACS+URLs+for+Fixed+Network

Estas URLs indicam **para qual ACS os dispositivos devem se apontar**,
dependendo da operadora.

------------------------------------------------------------------------

# 3️⃣ Verificação de Reporte via MongoDB

Após a configuração correta da URL de ACS pela operadora, é necessário
verificar se os dispositivos já iniciaram a comunicação com a
plataforma.

Isso pode ser validado consultando o banco **MongoDB** utilizado pelo
ACS.

Objetivo da verificação:

-   Confirmar que o dispositivo enviou **Inform**
-   Verificar último contato com o ACS
-   Validar criação do registro no banco

------------------------------------------------------------------------

# 4️⃣ Monitoramento de Dispositivos Não Integrados

Se o dispositivo já está se reportando, mas ainda **não foi integrado ao
fluxo de medições**, é necessário monitorar os logs.

### Servidor de monitoramento

    SP2SRVSQP003.dc01.ctech.local

### Diretório de logs

    /var/log/axtract

### Comando de monitoramento

``` bash
tail -f axtract_default.log | grep --line-buffered -i --color=always "8AC2D554G211646"
```

Este comando permite identificar:

-   chegada de dispositivos
-   erros de integração
-   falhas de execução de cenários

------------------------------------------------------------------------

# 5️⃣ Estrutura de Servidores

A integração utiliza diferentes ambientes.

------------------------------------------------------------------------

## Jumpserver

Servidor utilizado como **ponto inicial de acesso administrativo** aos
ambientes internos.

------------------------------------------------------------------------

## Ambiente de Desenvolvimento

Servidor:

    SP2SRVSQP004.dc01.ctech.local

Chroot:

    /opt/axtract_homol

Inventário Ansible:

    /opt/axtract-ansible/contrib-project/tools/ansible/inventory

Função:

-   execução de playbooks
-   testes de configuração
-   validação inicial

------------------------------------------------------------------------

## Ambiente de Homologação

Servidor:

    SP2SRVSQP003.dc01.ctech.local

Chroot:

    /opt/axtract_homol

Arquivo principal:

    homol-measurement-tr143-collector.j2

Playbooks:

    /opt/axtract-ansible/contrib-project/tools/ansible/

Função:

-   validação antes do deploy em produção

------------------------------------------------------------------------

## Ambiente de Produção

Servidores:

    SP2SRVSQP008.dc01.ctech.local
    SP2SRVSQP009.dc01.ctech.local

Chroot:

    /opt/axtract_fe

Função:

-   execução dos cenários em produção
-   coleta de métricas TR-143

------------------------------------------------------------------------

# 6️⃣ Identificação de Problemas via Logs

Os principais arquivos utilizados para diagnóstico são:

    /var/log/axtract/axtract_collectors-tr143_diagnostics.log
    /var/log/axtract/axtract_collectors.log
    /var/log/axtract/axtract_default.log

Estes logs permitem identificar:

-   falhas de execução
-   problemas de comunicação com o CPE
-   erros de configuração

------------------------------------------------------------------------

# 7️⃣ Configuração de Modelos de Dispositivos

Cada fabricante possui **modelos específicos de configuração**.

Passos:

1.  Acesse o diretório de modelos
2.  Localize o modelo correspondente ao equipamento
3.  Valide a configuração existente

Exemplo:

    Huawei

Objetivo:

-   garantir que o modelo esteja compatível com o dispositivo
-   validar parâmetros utilizados nos cenários TR-143

------------------------------------------------------------------------

# 8️⃣ Inclusão no Inventário Ansible

Após validar as etapas anteriores, o dispositivo deve ser incluído no
inventário.

### Passo 1 -- Acesso ao servidor

Servidor onde o Ansible é executado:

    SP2SRVSQP004.dc01.ctech.local

### Passo 2 -- Navegar até o inventário

    /opt/axtract/contrib-project/tools/ansible/inventory

### Passo 3 -- Verificar branch

    homologation

### Passo 4 -- Editar arquivo

    homol-measurement-tr143-collector.j2

Adicionar o dispositivo ao proxy:

    rqual_acs

------------------------------------------------------------------------

# 9️⃣ Adição de Cenários de Teste

Após adicionar o dispositivo ao inventário, é necessário incluir os
cenários de teste.

Arquivo:

    scenarios_measurement_coll.j2

Função:

-   definir quais medições serão executadas
-   associar o dispositivo ao fluxo de coleta

------------------------------------------------------------------------

# 🔟 Validação Local

Antes de enviar as alterações ao laboratório, execute testes locais.

Comando:

``` bash
ansible-playbook <nome_do_playbook>
```

Objetivo:

-   validar sintaxe
-   verificar dependências
-   confirmar execução correta

------------------------------------------------------------------------

# 1️⃣1️⃣ Commit e Envio ao Laboratório

Verifique as alterações realizadas.

``` bash
git status
```

Consulte a documentação oficial:

https://wiki.axiros.com/spaces/OMS/pages/332672621/Training+Sessions

Após validação:

1.  realizar commit
2.  enviar alterações ao laboratório

------------------------------------------------------------------------

# 1️⃣2️⃣ Finalização

Após o deploy das alterações:

Reiniciar os servidores de produção para aplicar as mudanças.

Servidores:

    SP2SRVSQP008.dc01.ctech.local
    SP2SRVSQP009.dc01.ctech.local

A reinicialização garante que:

-   novas configurações sejam carregadas
-   cenários sejam executados corretamente
-   dispositivos passem a ser monitorados.

------------------------------------------------------------------------

# 📌 Observação Final

Sempre validar:

-   conectividade do dispositivo
-   modelo de dados suportado
-   configuração do inventário
-   execução correta do playbook

Esse processo garante uma **integração segura e consistente de
dispositivos na plataforma Axiros**.

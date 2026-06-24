





























# Introdução



**Documento para Integração de Dispositivos – ****Osiptel**

Este documento descreve as etapas para integrar dispositivos na plataforma Axiros, incluindo verificações, configurações, monitoramento e validações. As imagens mencionadas (image1.png a image34.png) devem ser inseridas nos locais indicados para ilustrar os passos.















































# 1. Verificação Inicial de Dispositivos

Antes de iniciar a integração, é necessário verificar a lista de dispositivos e seus respectivos IPs. Consulte a wiki da Axiros para obter as URLs corretas para apontamento dos dispositivos, dependendo da operadora:

**Wiki da Axiros**: 

**Imagem de Referência**: *image1.png* para ilustrar a lista de dispositivos e IPs.











































# 2. Apontamento dos Dispositivos

Após a configuração correta das URLs pela operadora, verifique se os dispositivos iniciaram os reportes na plataforma. Isso pode ser feito por meio de consultas no banco MongoDB, conforme o exemplo abaixo:

**Consulta no ****MongoDB**: 

Realize a consulta para confirmar o reporte dos dispositivos.

**Imagem de Referência**: *image2.png* para mostrar o resultado da consulta no MongoDB.



































# 3. Monitoramento de Dispositivos Não Integrados

Para dispositivos que já se reportam, mas ainda não estão integrados, monitore os logs no servidor **SP2SRVSQP003.dc****01.ctech****.local**, no diretório /var/log/axtract. 

**Comando de Monitoramento**:

tail -f axtract_default.log | grep --line-buffered -i --color=always "8AC2D554G211646"

**Imagem de Referência**: Log de monitoramento. 

**Logs Relevantes**

Os seguintes logs devem ser verificados para identificar problemas:

/var/log/axtract/axtract_collectors-tr143_diagnostics.log (fluxo de diagnósticos)

/var/log/axtract/axtract_collectors.log

/var/log/axtract/axtract_default.log

**Imagem de Referência**: *image4.png* para mostrar exemplos de erros nos logs. 













# 4. Lista de Servidores

Abaixo está a lista de servidores utilizados no processo de integração:

**Jumpserver**

**Função**: Ponto de acesso inicial.

**Imagem de Referência**: Acesso ao jumpserver.



**Dev Station: SP2SRVSQP004.dc****01.ctech****.local**

**Chroot**** Path**: /opt/axtract_homol

**Playbooks**: /opt/axtract-ansible/contrib-project/tools/ansible/inventory

**Função**: Servidor para execução do ansible-playbook.

**Imagem de Referência**: *image6.png* para mostrar a configuração do servidor. 

**Dev Homologation: SP2SRVSQP003.dc****01.ctech****.local**

**Chroot**** Path**: /opt/axtract_homol

**Arquivo de Configuração**: homol-measurement-tr143-collector.j2

**Playbooks**: /opt/axtract-ansible/contrib-project/tools/ansible/

**Imagem de Referência**: Inserir *image7.png* para exibir a configuração do ambiente de homologação.

**Servidores de Produção**

**SP2SRVSQP008.dc****01.ctech****.local**

**SP2SRVSQP009.dc****01.ctech****.local**

**Chroot**** Path**: /opt/axtract_fe

**Imagem de Referência**: Inserir *image8.png* para detalhar o ambiente de produção.

# 5. Configuração de Modelos de Dispositivos

Acesse os diretórios de modelos de dispositivos para configurar os parâmetros necessários. Exemplo: modelo Huawei.

**Diretório de Modelos**: Consultar no servidor correspondente.

**Imagem de Referência**: *image9.png* para mostrar o diretório de modelos e a configuração do Huawei. 







































# 6. Atualização do Inventário

Após validar as etapas anteriores, inclua os dispositivos no inventário para monitoramento e gerenciamento:

Acesse o servidor **SP2SRVSQP004.dc****01.ctech****.local**.

Navegue até o diretório: /opt/axtract/contrib-project/tools/ansible/inventory.

Certifique-se de estar na branch **homologation**.

Edite o arquivo homol-measurement-tr143-collector.j2 para adicionar os dispositivos a serem testados na plataforma Axess, utilizando o proxy rqual_acs.

**Imagem de Referência**: *image10.png* para ilustrar a edição do inventário. 

**Adição de Cenários**

Adicione os cenários de teste no arquivo scenarios_measurement_coll.j2.

**Imagem de Referência**: *image11.png* para mostrar a configuração dos cenários. 





















# 7. Validação Local com Ansible

Execute o ansible-playbook localmente para validar as configurações:

No servidor **SP2SRVSQP004**, execute:

ansible-playbook <nome_do_playbook>

Verifique se não há falhas na execução.

**Imagem de Referência**: *image12.png* para exibir o resultado da execução do ansible-playbook. 



















# 8. Commit das Alterações

Após validar localmente, faça o commit das alterações para o laboratório:

Verifique as alterações com:

git status

**Imagem de Referência**: *image13.png* para mostrar o resultado do git status. 

Envie as alterações para o laboratório:

Consulte a wiki da Axiros para o processo completo: .

**Imagem de Referência**: *image14.png* para ilustrar o processo de envio. 







































# 9. Reinicialização dos Servidores

Após o envio das alterações e validação bem-sucedida, reinicie os servidores de produção:

**SP2SRVSQP00****3****.dc****01.ctech****.local**

**SP2SRVSQP00****4****.dc****01.ctech****.local**

**Imagem de Referência**: *image15.png* para mostrar o processo de reinicialização. 



































# 10. Observações Finais

Certifique-se de que todas as imagens (image1.png a image34.png) sejam incluídas nos locais indicados para facilitar o entendimento.

Para mais detalhes sobre o processo de integração, consulte a wiki da Axiros: .

**Imagem de Referência**: *Login no **confluence*


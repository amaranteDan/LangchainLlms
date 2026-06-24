



































# Introdução





Agora já temos condições para acessar a plataforma Axess e enviar dados e verificar os resultados, como no exemplo a seguir: 







# Configurando parâmetros para teste do dispositivo









# Verificando os resultados

















# Validando os testes realizados na plataforma Axess







Quando não há retorno, é necessário validar com os parâmetros que podem ser coletados.





Para SPV podemos usar os seguintes dados.

Datamodel.

["Device."]





# Testes de download





{"Device.IP.Diagnostics.DownloadDiagnostics.NumberOfConnections": 5, "Device.IP.Diagnostics.DownloadDiagnostics.TimeBasedTestDuration": 15, "Device.IP.Diagnostics.DownloadDiagnostics.DownloadURL": "", "Device.IP.Diagnostics.DownloadDiagnostics.DiagnosticsState": "Requested"}







# Testes de Upload





{"Device.IP.Diagnostics.UploadDiagnostics.TestFileLength": 3850000000, "Device.IP.Diagnostics.UploadDiagnostics.UploadURL": "", "Device.IP.Diagnostics.UploadDiagnostics.DiagnosticsState": "Requested"}



Para validar os resultados tanto de download como de upload, usamos a ferramenta tr143_tools:











# Colar os resultados no campo











# Impressão dos resultados









Scheduled Inform Validation

{

'DelaySeconds': 10,

'CommandKey': 'Ax ScheduleInform'

}



Testes de Ipping:



{"Device.IP.Diagnostics.IPPing.NumberOfRepetitions": 5, "Device.IP.Diagnostics.IPPing.Timeout": 500, "Device.IP.Diagnostics.IPPing.DiagnosticsState": "Requested", "Device.IP.Diagnostics.IPPing.Host": "172.83.41.53"}
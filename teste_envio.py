import os
from send_sandeco import SendSandeco

sender = SendSandeco()

# Número de telefone para enviar a mensagem
#celular = "5571988246463" # Sandoval
celular = "5571999190922" # Agente Sand
#celular = "5571988521462" # Juju
#celular = "5571988501462" # Déa


#sender.textMessage(number=celular,
#                  msg="Olá, Tudo bem? Agente Sand.",)

#pdf_file = os.path.join('temp','Attention Is All You Need.pdf')
#sender.PDF(number=celular, 
#           pdf_file=pdf_file, 
#           caption="Attention Is All You Need")

#image = os.path.join('temp','mafalda.png')
#sender.image(number=celular,
#             image_file=image,
#             caption="Mafalda linda")


# Caminho para salvar o vídeo na pasta 'temp'

# Caminho do vídeo dentro da pasta 'temp'
# Caminho absoluto para o vídeo
#video_path = os.path.join('temp', 'video.mp4')

# Caminho absoluto para o vídeo
video_path = r"C:\Temp\video.mp4"

# Verificar se o arquivo existe
if not os.path.isfile(video_path):
    raise FileNotFoundError(f"Arquivo '{video_path}' não encontrado.")

# Enviar o vídeo
resposta = sender.video(
    number=celular,
    video_file=video_path,
    caption="Sandeco"
)

# Exibir a resposta
# print(f"Resposta do envio: {resposta}")

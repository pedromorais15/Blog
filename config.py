SECRET_KEY = "Bl0gP3dr0"     # senha secreta para sessão e outras coisas
USUARIO_ADMIN = "pedro"        # senha do adm (alterar para uma mais segura
SENHA_ADMIN = "pedro"          # senha do adm (alterar para uma mais segura

# Variável de controle de ambiente, poderá ser "local" ou "produção"
ambiente = "local"

if ambiente == "produção":
	# ------ INFORMAÇÕES DO SEU BLOG LOCAL, DEIXE COMO ESTÁ
	HOST = "localhost"
	USER = "root"
	PASSWORD = "senai"
	DATABASE = "blog_pedro"
elif ambiente == "produção":
	# ------ INFORMAÇÕES VINDAS DO DATABASE DO PYTHON ANYWHERE
	HOST =  "pedromorais.mysql.pythonanywhere-services.com"
	USER = "pedromorais"
	PASSWORD = "pe150808"
	DATABASE = "pedromorais$Blog_pedro"
import mysql.connector
from werkzeug.security import check_password_hash
from config import * # importando as variáveis do config.py


# Função para se conectar ao Banco de Dados SQL
def conectar():
    conexao = mysql.connector.connect(
        host=HOST,   # variável do config.py
        user=USER,   # variável do config.py
        password=PASSWORD,   # variável do config.py
        database=DATABASE   # variável do config.py
    )
    if conexao.is_connected():
        print("Conexão com BD OK!")
    
    return conexao

# ===================================
# Listar posts
# ===================================
def listar_post():
    """Retorna todos os posts ativos com dados do usuário, usando foto padrão se nula."""
    try:
        with conectar() as conexao:
            cursor = conexao.cursor(dictionary=True)
            # Adicionado IFNULL para garantir que sempre haja um valor para 'foto'
            sql = (
                "SELECT p.*, u.user, IFNULL(u.foto, 'default.png') AS foto "
                "FROM post p "
                "INNER JOIN usuario u ON u.idUsuario = p.idUsuario "
                "WHERE u.ativo = 1 "
                "ORDER BY idPost DESC"
            )
            cursor.execute(sql)
            return cursor.fetchall()
    except mysql.connector.Error as erro:
        # Padronização da mensagem de erro
        print(f"ERRO DE BD! ERRO: {erro}")
        return []

# ===================================
# Listar usuários
# ===================================
def listar_usuarios():
    """Retorna todos os usuários cadastrados."""
    try:
        with conectar() as conexao:
            cursor = conexao.cursor(dictionary=True)
            cursor.execute("SELECT * FROM usuario")
            return cursor.fetchall()
    except mysql.connector.Error as erro:
        # Padronização da mensagem de erro
        print(f"ERRO DE BD! ERRO: {erro}")
        return []

# ===================================
# Adicionar post
# ===================================
def adicionar_post(titulo, conteudo, idUsuario):
    """Adiciona um novo post ao banco de dados."""
    try:
        with conectar() as conexao:
            cursor = conexao.cursor()
            sql = "INSERT INTO post (titulo, conteudo, idUsuario) VALUE (%s, %s, %s)"
            cursor.execute(sql, (titulo, conteudo, idUsuario))
            conexao.commit()
            return True
    except mysql.connector.Error as erro:
        conexao.rollback() # Adicionado rollback
        # Padronização da mensagem de erro
        print(f"ERRO DE BD! ERRO: {erro}")
        return False

# ===================================
# Adicionar usuário
# ===================================
def adicionar_usuario(nome, usuario, senha, foto):
    """Adiciona um novo usuário ao banco de dados."""
    try:
        with conectar() as conexao:
            cursor = conexao.cursor()
            sql = "INSERT INTO usuario (nome, user, senha, foto) VALUE (%s, %s, %s, %s)"
            cursor.execute(sql, (nome, usuario, senha, foto))
            conexao.commit()
            return True, "ok"
    except mysql.connector.Error as erro:
        conexao.rollback() # Adicionado rollback
        # Padronização da mensagem de erro
        print(f"ERRO DE BD! ERRO: {erro}")
        return False, erro

# ===================================
# Verificar usuário
# ===================================
def verificar_usuario(usuario, senha):
    """Verifica se as credenciais do usuário são válidas."""
    try:
        with conectar() as conexao:
            cursor = conexao.cursor(dictionary=True)
            sql = "SELECT * FROM usuario WHERE user = %s"
            cursor.execute(sql, (usuario,))
            usuario_encontrado = cursor.fetchone()

            if usuario_encontrado:
                # Permite login com senha padrão não hasheada (1234)
                if usuario_encontrado['senha'] == '1234' and senha == '1234':
                    return True, usuario_encontrado

                # Verifica a senha hasheada
                if check_password_hash(usuario_encontrado['senha'], senha):
                    return True, usuario_encontrado

                # Se o usuário foi encontrado, mas a senha falhou
                return False, None
            
            # Usuário não encontrado
            return False, None
    except mysql.connector.Error as erro:
        # Padronização da mensagem de erro
        print(f"ERRO DE BD! ERRO: {erro}")
        return False, None

# ===================================
# Alterar status
# ===================================
def alterar_status(idUsuario):
    """Alterna o status 'ativo' (1/0) do usuário."""
    try:
        with conectar() as conexao:
            cursor = conexao.cursor(dictionary=True)
            
            # 1. Busca o status atual
            sql_select = "SELECT ativo FROM usuario WHERE idUsuario = %s"
            cursor.execute(sql_select, (idUsuario,))
            status = cursor.fetchone()

            # 2. Define a query de update
            if status['ativo']:
                sql_update = "UPDATE usuario SET ativo = 0 WHERE idUsuario = %s"
            else:
                sql_update = "UPDATE usuario SET ativo = 1 WHERE idUsuario = %s"

            # 3. Executa a atualização
            cursor.execute(sql_update, (idUsuario,))
            conexao.commit()
            return True
    except mysql.connector.Error as erro:
        conexao.rollback() # Adicionado rollback
        # Padronização da mensagem de erro
        print(f"ERRO DE BD! ERRO: {erro}")
        return False

# ===================================
# Excluir usuário
# ===================================
def delete_usuario(idUsuario):
    """Exclui um usuário do banco de dados."""
    try:
        with conectar() as conexao:
            cursor = conexao.cursor()
            sql = "DELETE FROM usuario WHERE idUsuario = %s"
            cursor.execute(sql, (idUsuario,))
            conexao.commit()
            return True
    except mysql.connector.Error as erro:
        conexao.rollback() # Adicionado rollback
        # Padronização da mensagem de erro
        print(f"ERRO DE BD! ERRO: {erro}")
        return False

# ===================================
# Atualizar post
# ===================================
def atualizar_post(titulo, conteudo, idPost):
    """Atualiza o título e conteúdo de um post."""
    try:
        with conectar() as conexao:
            cursor = conexao.cursor()
            sql = "UPDATE post SET titulo=%s, conteudo=%s WHERE idPost=%s"
            cursor.execute(sql, (titulo, conteudo, idPost))
            conexao.commit()
            return True
    except mysql.connector.Error as erro:
        conexao.rollback() # Adicionado rollback
        # Padronização da mensagem de erro
        print(f"ERRO DE BD! ERRO: {erro}")
        return False

# ===================================
# Totais
# ===================================
def totais():
    """Retorna a contagem total de posts e usuários."""
    try:
        with conectar() as conexao:
            cursor = conexao.cursor(dictionary=True)
            
            # Total de posts
            cursor.execute("SELECT COUNT(*) AS total_posts FROM post")
            total_posts = cursor.fetchone()
            
            # Total de usuários
            cursor.execute("SELECT COUNT(*) AS total_usuarios FROM usuario")
            total_usuarios = cursor.fetchone()
            
            return total_posts, total_usuarios
    except mysql.connector.Error as erro:
        # Padronização da mensagem de erro
        print(f"ERRO DE BD! ERRO: {erro}")
        return None, None

# ===================================
# Reset senha
# ===================================
def reset_senha(idUsuario):
    """Reseta a senha de um usuário para '1234'."""
    try:
        with conectar() as conexao:
            cursor = conexao.cursor()
            sql = "UPDATE usuario SET senha = '1234' WHERE idUsuario = %s"
            cursor.execute(sql, (idUsuario,))
            conexao.commit()
            return True
    except mysql.connector.Error as erro:
        conexao.rollback() # Adicionado rollback
        # Padronização da mensagem de erro
        print(f"ERRO DE BD! ERRO: {erro}")
        return False

# ===================================
# Alterar senha
# ===================================
def alterar_senha(senha_hash, idUsuario):
    """Altera a senha do usuário com um novo hash."""
    try:
        with conectar() as conexao:
            cursor = conexao.cursor()
            sql = "UPDATE usuario SET senha = %s WHERE idUsuario = %s"
            cursor.execute(sql, (senha_hash, idUsuario))
            conexao.commit()
            return True
    except mysql.connector.Error as erro:
        conexao.rollback() # Adicionado rollback
        # Padronização da mensagem de erro
        print(f"ERRO DE BD! ERRO: {erro}")
        return False

# ===================================
# Editar perfil
# ===================================
def editar_perfil(nome, user, nome_foto, idUsuario):
    """Atualiza as informações de perfil (nome, usuário e foto)."""
    try:
        with conectar() as conexao:
            cursor = conexao.cursor()
            sql = "UPDATE usuario SET nome=%s, user=%s, foto=%s WHERE idUsuario=%s"
            cursor.execute(sql, (nome, user, nome_foto, idUsuario))
            conexao.commit()
            return True
    except mysql.connector.Error as erro:
        conexao.rollback() # Adicionado rollback
        # Padronização da mensagem de erro
        print(f"ERRO DE BD! ERRO: {erro}")
        return False
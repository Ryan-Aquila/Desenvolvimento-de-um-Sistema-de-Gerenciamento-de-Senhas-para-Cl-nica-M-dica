import banco

def cadastrar_nome(tabela, nome):
    if tabela not in ("consultorios", "especialidades"):
        raise ValueError("Cadastro inválido.")
    if not nome.strip():
        raise ValueError("Informe o nome.")
    return banco.executar(f"INSERT INTO {tabela}(nome) VALUES (?)", (nome.strip(),))

def vincular(cid, eid):
    with banco.conectar() as con:
        con.execute("BEGIN IMMEDIATE")
        if con.execute("SELECT 1 FROM vinculos WHERE consultorio=? AND especialidade=?", (cid,eid)).fetchone():
            raise ValueError("Vínculo já cadastrado.")
        if con.execute("SELECT COUNT(*) FROM vinculos WHERE consultorio=?", (cid,)).fetchone()[0] >= 3:
            raise ValueError("Máximo de três especialidades por consultório.")
        con.execute("INSERT INTO vinculos VALUES (?,?)", (cid,eid))

def cadastrar_especialista(nome, usuario, senha, cid, eid):
    if not all(x.strip() for x in (nome, usuario, senha)):
        raise ValueError("Preencha todos os campos.")
    return banco.executar("""INSERT INTO especialistas(nome, usuario, senha, consultorio, especialidade)
        VALUES (?,?,?,?,?)""", (nome.strip(),usuario.strip(),senha,cid,eid))

def remover_especialista(sid):
    with banco.conectar() as con:
        con.execute("BEGIN IMMEDIATE")
        dados = con.execute("SELECT especialidade FROM especialistas WHERE id=?", (sid,)).fetchone()
        if not dados:
            raise ValueError("Especialista inexistente.")
        eid = dados[0]
        if con.execute("SELECT 1 FROM senhas WHERE especialidade=? AND status='Aguardando'", (eid,)).fetchone():
            if con.execute("SELECT COUNT(*) FROM especialistas WHERE especialidade=?", (eid,)).fetchone()[0] == 1:
                raise ValueError("Há pacientes aguardando o último especialista.")
        con.execute("DELETE FROM especialistas WHERE id=?", (sid,))

--FUNÇÃO PARA ALTERAR A PASSWORD DE UM CLIENTE ATRAVÉS DO SEU EMAIL
CREATE OR REPLACE FUNCTION f_alterar_senha(p_email VARCHAR, p_nova_senha VARCHAR)
RETURNS void AS $$
DECLARE
    v_id_cliente INT;
BEGIN
    -- Verifica se o email existe
    SELECT id_cliente INTO v_id_cliente FROM clientes WHERE email_cliente = p_email;
    IF NOT FOUND THEN
        RAISE EXCEPTION 'Email não encontrado.';
    END IF;

    -- Atualiza a senha do cliente
    UPDATE clientes SET password_cliente = p_nova_senha WHERE id_cliente = v_id_cliente;
END;
$$ LANGUAGE plpgsql;

--CHAMAR FUNÇÃO f_alterar_senha
SELECT f_alterar_senha('pd17183@gmail.com', 'xpto321');
--FIM FUNÇÃO ALTERAR PASSWORD CLIENTE
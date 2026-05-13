USE StreamMusic;
GO

-- INSERTAR USUARIO
CREATE PROCEDURE Usuarios.sp_InsertarUsuario
    @nombre VARCHAR(100),
    @Email VARCHAR(150),
    @tipo VARCHAR(20)
AS
BEGIN

    INSERT INTO Usuarios.Usuario(nombre, Email, tipo)
    VALUES(@nombre, @Email, @tipo)

END
GO

-- CONSULTAR USUARIOS
CREATE PROCEDURE Usuarios.sp_ConsultarUsuarios
AS
BEGIN

    SELECT * FROM Usuarios.Usuario

END
GO

-- ACTUALIZAR USUARIO
CREATE PROCEDURE Usuarios.sp_ActualizarUsuario
    @id_Usuario INT,
    @nombre VARCHAR(100),
    @Email VARCHAR(150),
    @tipo VARCHAR(20)
AS
BEGIN

    UPDATE Usuarios.Usuario
    SET nombre = @nombre,
        Email = @Email,
        tipo = @tipo
    WHERE id_Usuario = @id_Usuario

END
GO

-- ELIMINAR USUARIO
CREATE PROCEDURE Usuarios.sp_EliminarUsuario
    @id_Usuario INT
AS
BEGIN

    DELETE FROM Usuarios.Usuario
    WHERE id_Usuario = @id_Usuario

END
GO
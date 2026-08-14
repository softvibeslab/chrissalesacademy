# Seguridad de la información

Este repositorio no debe contener credenciales ni información privada de clientes.

No subir:

- Tokens, contraseñas, API keys o llaves privadas.
- Archivos `.env` o credenciales OAuth.
- Datos personales no autorizados.
- Información operacional privada de una organización cliente.
- Conocimiento que mezcle datos entre clientes o workspaces.

Antes de cada publicación, ejecutar:

```bash
python3 scripts/validate_knowledge_base.py
```

Si se detecta un secreto, debe revocarse o rotarse inmediatamente; eliminarlo del último commit no garantiza que haya desaparecido del historial de Git.

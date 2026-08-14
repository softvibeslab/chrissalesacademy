# Chris Sales Academy

Repositorio central de la base de conocimiento de **Sales Academy**.

Sales Academy convierte el conocimiento autorizado de una organización —procesos, guiones, entrenamientos, objeciones y mejores prácticas— en un sistema privado para apoyar a reps y líderes de ventas.

## Contenido

- [`knowledge-base/`](knowledge-base/) — fuente documental consolidada.
- [`knowledge-base/00_FUENTE_DE_VERDAD.md`](knowledge-base/00_FUENTE_DE_VERDAD.md) — reglas canónicas.
- [`knowledge-base/manifest.json`](knowledge-base/manifest.json) — índice legible por máquinas.
- [`scripts/validate_knowledge_base.py`](scripts/validate_knowledge_base.py) — validación de integridad y seguridad.

## Estados de autoridad

- **CONFIRMADO:** regla estable o comportamiento verificado.
- **PROPUESTA:** idea útil todavía no aprobada como compromiso.
- **HISTÓRICO:** contexto que puede estar desactualizado.
- **POR RESOLVER:** decisión abierta que no debe presentarse como hecho.

## Uso

1. Leer `knowledge-base/00_FUENTE_DE_VERDAD.md`.
2. Consultar únicamente los documentos necesarios para la tarea.
3. Respetar las etiquetas de autoridad y el orden de precedencia.
4. No convertir propuestas, precios históricos o decisiones abiertas en promesas.

## Validación local

Terminal:

```bash
python3 scripts/validate_knowledge_base.py
```

Ejecuta esta validación antes de publicar cambios en el repositorio.

## Reglas esenciales

- Nombre público: **Sales Academy**.
- Español por defecto; las etiquetas oficiales de UI pueden permanecer en inglés.
- Usar **plataforma** y **rep/representante** en copy comercial.
- El Smart Agent es sales-only y aprende únicamente de conocimiento autorizado.
- Los datos y el conocimiento de distintas organizaciones nunca se mezclan.
- No incluir credenciales, tokens, llaves privadas ni secretos en el repositorio.

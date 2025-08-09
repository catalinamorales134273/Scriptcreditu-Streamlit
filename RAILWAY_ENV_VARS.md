# Variables de Entorno para Railway

## Variables Obligatorias

Configura estas variables en Railway Dashboard > Variables:

### Django
```
SECRET_KEY=tu-clave-secreta-super-larga-y-aleatoria-aqui
DEBUG=False
ALLOWED_HOSTS=*.railway.app
```

### Railway
```
RAILWAY_ENVIRONMENT=production
```

### Base de Datos (Opcional - Railway puede auto-configurar)
```
PGDATABASE=railway
PGUSER=postgres
PGPASSWORD=[auto-generado por Railway]
PGHOST=[auto-generado por Railway]
PGPORT=5432
```

## Cómo Configurar en Railway

1. **Ve a tu proyecto en Railway Dashboard**
2. **Click en "Variables" tab**
3. **Agrega cada variable**:
   - Name: `SECRET_KEY`
   - Value: `django-insecure-CAMBIA-ESTO-POR-ALGO-MUY-SEGURO-Y-ALEATORIO`
   
4. **Para SECRET_KEY seguro**, usa:
   ```python
   import secrets
   print('django-insecure-' + secrets.token_urlsafe(50))
   ```

## Base de Datos PostgreSQL

Railway puede agregar PostgreSQL automáticamente:
1. **En tu proyecto, click "+"**
2. **Selecciona "Database"**
3. **Elige "PostgreSQL"**
4. **Railway configurará automáticamente las variables de BD**

## Verificación

Después de configurar las variables:
1. **Railway re-desplegará automáticamente**
2. **Ve a "Deployments" para ver el progreso**
3. **Una vez completado, tendrás una URL pública**

## Troubleshooting

- Si el despliegue falla, revisa los logs en "Deployments"
- Asegúrate de que todas las variables estén configuradas
- La primera vez puede tardar varios minutos

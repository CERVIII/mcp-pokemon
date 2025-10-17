# Contribuir a Pokemon Merchant

¡Gracias por tu interés en contribuir! Este es un proyecto educativo que demuestra la integración de MCP, AP2 y Gemini AI.

## 🚀 Cómo Empezar

1. **Fork el repositorio**
2. **Clona tu fork**
   ```bash
   git clone https://github.com/CERVIII/mcp-pokemon.git
   cd mcp-pokemon/ap2-integration
   ```

3. **Instala dependencias**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configura tu API Key**
   ```bash
   cp .env.example .env
   # Edita .env y agrega tu GOOGLE_API_KEY
   ```

5. **Ejecuta los tests**
   ```bash
   python3.11 test_adk_mew.py
   ```

## 📋 Áreas de Contribución

### 🐛 Reportar Bugs
- Usa el sistema de Issues de GitHub
- Incluye pasos para reproducir
- Versión de Python y dependencias

### ✨ Nuevas Características
- Abre un Issue primero para discutir
- Sigue el estilo de código existente
- Agrega tests si es posible

### 📚 Documentación
- Mejoras en README
- Ejemplos de uso
- Tutoriales

### 🧪 Testing
- Casos de prueba adicionales
- Mejoras en cobertura

## 🎨 Estilo de Código

- **Python**: PEP 8
- **Line length**: 79 caracteres máximo
- **Docstrings**: Google style
- **Type hints**: Recomendado

## 🔧 Proceso de Desarrollo

1. Crea una rama para tu feature
   ```bash
   git checkout -b feature/mi-nueva-caracteristica
   ```

2. Haz tus cambios
3. Ejecuta tests
4. Commit con mensaje descriptivo
   ```bash
   git commit -m "feat: descripción breve del cambio"
   ```

5. Push a tu fork
   ```bash
   git push origin feature/mi-nueva-caracteristica
   ```

6. Abre un Pull Request

## 📝 Convenciones de Commits

Usamos [Conventional Commits](https://www.conventionalcommits.org/):

- `feat:` - Nueva característica
- `fix:` - Corrección de bug
- `docs:` - Cambios en documentación
- `style:` - Formato de código
- `refactor:` - Refactorización
- `test:` - Tests
- `chore:` - Mantenimiento

## 🧪 Tests

Asegúrate de que todos los tests pasen antes de enviar un PR:

```bash
python3.11 test_adk_mew.py
```

## 📄 Licencia

Al contribuir, aceptas que tus contribuciones se licencien bajo la licencia MIT del proyecto.

## 🤝 Código de Conducta

- Sé respetuoso
- Acepta críticas constructivas
- Enfócate en lo mejor para el proyecto
- Muestra empatía

## 💡 Ideas de Contribución

- [ ] Soporte para más modelos de Gemini
- [ ] Tests unitarios adicionales
- [ ] Interfaz web mejorada
- [ ] Soporte para más generaciones de Pokémon
- [ ] Documentación en inglés
- [ ] Docker support
- [ ] CI/CD con GitHub Actions

## 📞 Contacto

Si tienes preguntas:
- Abre un Issue
- Revisa la documentación en [README.md](README.md)
- Consulta [README_GEMINI.md](README_GEMINI.md) para detalles de Gemini

¡Gracias por contribuir! 🎮✨

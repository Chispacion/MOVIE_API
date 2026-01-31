# 📚 Documentación de la API basada en TMDB

## 🔹 Descripción general

**¿Qué hace la API?**

- Esta API consume [The Movie Database (TMDB)](https://www.themoviedb.org/) para ofrecer información sobre películas y actores.
- Permite buscar películas por título y obtener las películas en las que ha participado un actor por su nombre.

**¿Qué información devuelve?**

- Metadatos de películas: `id`, `title`, `overview`, `release_date`, `vote_average`, entre otros.

**¿Para qué sirve?**

- Facilita la consulta de datos de películas y actores desde TMDB a través de endpoints propios, listos para ser consumidos por aplicaciones cliente.

---

## 🔹 Endpoints públicos

### 1️⃣ Buscar películas por título

- **URL:** `GET /movies/search`
- **Parámetros:**
  - `query` (string) — obligatorio, título de la película a buscar.
  - `page` (int) — opcional, número de página (por defecto `1`).

**Ejemplo de uso:**

```bash
curl -X GET "http://127.0.0.1:8000/movies/search?query=Matrix&page=1" -H "accept: application/json"
```

**Respuesta exitosa (ejemplo):**

```json
[
  {
    "id": 603,
    "title": "The Matrix",
    "overview": "Un programador descubre que la realidad es una simulación controlada por máquinas...",
    "release_date": "1999-03-30",
    "vote_average": 8.1
  }
]
```

**Manejo de errores:**

- `404 Not Found` — si no se encuentran películas que coincidan con el título:

```json
{ "detail": "No se encontraron películas con el título 'Matrix'" }
```

- `500 Internal Server Error` — si TMDB devuelve un error HTTP no manejado (por ejemplo, `401`, `429`).

---

### 2️⃣ Obtener películas de un actor por nombre

- **URL:** `GET /movies/actor/movies`
- **Parámetros:**
  - `actor_name` (string) — obligatorio, nombre del actor a consultar.

**Ejemplo de uso:**

```bash
curl -X GET "http://127.0.0.1:8000/movies/actor/movies?actor_name=Johnny%20Depp" -H "accept: application/json"
```

**Respuesta exitosa (ejemplo):**

```json
[
  {
    "id": 154,
    "title": "Pirates of the Caribbean: The Curse of the Black Pearl",
    "overview": "Jack Sparrow, un excéntrico pirata, intenta recuperar su barco...",
    "release_date": "2003-07-09",
    "vote_average": 7.8
  },
  {
    "id": 245,
    "title": "Edward Scissorhands",
    "overview": "Un joven con tijeras en lugar de manos vive aislado hasta que conoce a una familia amable...",
    "release_date": "1990-12-07",
    "vote_average": 7.9
  }
]
```

**Manejo de errores:**

- `404 Not Found` — si no se encuentra el actor o no tiene películas:

```json
{ "detail": "No se encontraron películas para el actor 'Johnny Depp'" }
```

- `500 Internal Server Error` — si TMDB responde con error HTTP no manejado.

---

## ⚠️ Códigos de error específicos del proyecto

| Código | Situación                                                                                        |
| ------ | ------------------------------------------------------------------------------------------------ |
| 404    | Actor no encontrado o búsqueda de películas sin resultados.                                      |
| 500    | Error de configuración (p. ej. `TMDB_API_KEY` no configurada) o error HTTP de TMDB no capturado. |

---

## 🔧 Requisitos y ejecución

1. Crear archivo `.env` con las variables:

```
TMDB_API_KEY=tu_api_key_aquí
TMDB_BASE_URL=https://api.themoviedb.org/3
```

2. Instalar dependencias (si no lo has hecho):

```bash
pip install -r requirements.txt
```

3. Ejecutar la API localmente:

```bash
uvicorn main:app --reload
```

4. Probar endpoints usando navegador, Postman o `curl`.

---

💡 **Notas importantes:**

- Los endpoints devuelven datos en español (`language=es-ES`) por defecto.
- La paginación está disponible en las búsquedas de películas (`page`).
- Para actores, se devuelve la lista completa de películas en las que han participado según los datos de TMDB.

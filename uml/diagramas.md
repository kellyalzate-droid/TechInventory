
# Diagramas UML – TechInventory

## 1. Diagrama de casos de uso

Este diagrama representa las principales funcionalidades disponibles en TechInventory.

```mermaid
flowchart LR
    U["Usuario del sistema"]
    A["Iniciar sesión"]
    B["Consultar dashboard"]
    C["Gestionar equipos"]
    D["Gestionar categorías"]
    E["Gestionar usuarios"]
    F["Registrar préstamos"]
    G["Registrar devoluciones"]
    H["Gestionar mantenimientos"]
    I["Consultar reportes"]
    J["Importar equipos desde Excel"]

    U --> A
    U --> B
    U --> C
    U --> D
    U --> E
    U --> F
    U --> G
    U --> H
    U --> I
    U --> J
```

## 2. Diagrama entidad-relación de la base de datos

Representa las cinco tablas y sus relaciones, según el archivo `schema.sql`.

```mermaid
erDiagram
    USUARIOS ||--o{ PRESTAMOS : registra
    USUARIOS ||--o{ MANTENIMIENTOS : registra
    CATEGORIAS ||--o{ EQUIPOS : clasifica
    EQUIPOS ||--o{ PRESTAMOS : tiene
    EQUIPOS ||--o{ MANTENIMIENTOS : recibe

    USUARIOS {
        int id PK
        varchar nombre
        varchar correo UK
        varchar contrasena
        timestamp fecha_creacion
        enum rol
        boolean estado
    }

    CATEGORIAS {
        int id PK
        varchar nombre UK
        varchar descripcion
    }

    EQUIPOS {
        int id PK
        varchar placa UK
        varchar serial UK
        varchar nombre
        varchar marca
        varchar modelo
        int categoria_id FK
        enum estado
        varchar ubicacion
        timestamp fecha_registro
    }

    PRESTAMOS {
        int id PK
        int equipo_id FK
        int usuario_id FK
        varchar responsable
        text observaciones
        timestamp fecha_prestamo
        datetime fecha_devolucion
    }

    MANTENIMIENTOS {
        int id PK
        int equipo_id FK
        int usuario_id FK
        text descripcion
        enum estado
        timestamp fecha_inicio
        datetime fecha_fin
    }
```

## 3. Diagrama de actividad: préstamo y devolución

Describe el flujo general de asignación de un equipo y su posterior devolución.

```mermaid
flowchart TD
    A([Inicio]) --> B[Ingresar al sistema]
    B --> C[Consultar equipos]
    C --> D{¿Equipo disponible?}
    D -- No --> E[Informar que no está disponible]
    E --> Z([Fin])
    D -- Sí --> F[Registrar préstamo]
    F --> G[Guardar préstamo en la base de datos]
    G --> H[Cambiar estado del equipo a Asignado]
    H --> I[Esperar devolución]
    I --> J[Registrar devolución]
    J --> K[Guardar fecha de devolución]
    K --> L[Cambiar estado del equipo a Disponible]
    L --> Z
```

## 4. Diagrama de arquitectura del sistema

Representa los tres entornos de uso y los servicios compartidos del proyecto.

```mermaid
flowchart TB
    subgraph CLIENTES["Entornos de uso"]
        W["Aplicación web<br/>Flask"]
        D["Aplicación de escritorio<br/>Python - Tkinter"]
        M["Aplicación móvil<br/>Android - Capacitor"]
    end

    M --> R["Aplicación web desplegada<br/>Render"]
    W --> R
    D --> DB["TiDB Cloud<br/>Base de datos MySQL"]
    R --> DB

    DB --> T1["Usuarios"]
    DB --> T2["Categorías"]
    DB --> T3["Equipos"]
    DB --> T4["Préstamos"]
    DB --> T5["Mantenimientos"]
```

## 5. Descripción de los diagramas

Los diagramas representan la estructura funcional y técnica de TechInventory. El modelo entidad-relación muestra las cinco tablas de la base de datos y sus relaciones mediante claves primarias y foráneas.

El diagrama de actividad describe el proceso de préstamo y devolución de equipos. El diagrama de casos de uso resume las funcionalidades principales del sistema y el diagrama de arquitectura muestra la interacción entre los entornos web, escritorio y móvil con la base de datos centralizada en TiDB Cloud.

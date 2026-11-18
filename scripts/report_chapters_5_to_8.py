import os
import docx
from docx.shared import Inches, Pt, RGBColor
from report_helpers import (
    add_heading_1, add_heading_2, add_heading_3, add_body, add_bullet,
    add_table, add_figure, add_code_block
)

def build_chapters_5_to_8(doc):
    # ==========================================
    # CHAPTER 5: SYSTEM SETUP AND ENVIRONMENT CONFIGURATION
    # ==========================================
    add_heading_1(doc, "CHAPTER 5: SYSTEM SETUP AND ENVIRONMENT CONFIGURATION")
    
    add_heading_2(doc, "5.1 Hardware Requirements")
    add_body(doc, "The computational infrastructure required to develop, host, and execute FridgeChef AI is characterized by modest resource footprints due to the strategic delegation of heavy multimodal neural inference to specialized cloud LPU hardware. The minimum and recommended hardware specifications across development workstations, production server nodes, and client access devices are detailed in Table 5.1:")
    
    hw_headers = ["Infrastructure Tier", "Minimum Specification", "Recommended Specification", "Architecture Purpose"]
    hw_data = [
        ["Development Workstation", "Intel Core i5 / AMD Ryzen 5, 8 GB RAM, 256 GB SSD", "Intel Core i7 / Apple M-Series, 16 GB RAM, 512 GB NVMe", "Local Docker orchestration, Vite compilation, Pytest suite"],
        ["Production API Host (Render)", "0.5 vCPU, 512 MB RAM (Containerized)", "1.0 vCPU, 1 GB RAM (High Concurrency)", "FastAPI async worker execution, image pre-processing"],
        ["Relational DB Host (Neon)", "Shared vCPU, 512 MB RAM, 3 GB Storage", "Dedicated Compute, 2 GB RAM, Autoscaling NVMe", "ACID transactional persistence, connection pooling"],
        ["Client Access Devices", "Smartphone (Android 9+ / iOS 13+), 2 GB RAM, Camera", "Modern Smartphone / Desktop, 4 GB+ RAM, HD Camera", "PWA execution, DOM rendering, image capture"],
    ]
    add_table(doc, hw_headers, hw_data, col_widths=[1.5, 1.8, 1.8, 1.5])

    add_heading_2(doc, "5.2 Software Requirements and Runtime Specifications")
    add_body(doc, "The software stack incorporates strictly verified runtime versions to guarantee cross-environment reproducibility and eliminate dependency conflicts:")
    
    sw_headers = ["Software Component", "Runtime / Package Version", "Operational Role in System Architecture"]
    sw_data = [
        ["Operating System", "Windows 11 / Ubuntu 22.04 LTS", "Host operating system for local development and container execution"],
        ["Python Runtime", "Python 3.11.9 (64-bit)", "Core backend execution environment with modern type hints and asyncio"],
        ["FastAPI Framework", "FastAPI v0.115.0+", "Asynchronous RESTful API routing, dependency injection, OpenAPI docs"],
        ["Pydantic Engine", "Pydantic v2.10.0+", "High-performance data validation with extra='forbid' boundary checks"],
        ["Relational Database", "PostgreSQL 16 / 17", "ACID relational persistence, JSONB document querying, indexing"],
        ["Database Driver / ORM", "SQLAlchemy 2.0.40, psycopg 3.2.4", "Async-ready ORM with parameterized SQL execution and connection pooling"],
        ["Database Migrations", "Alembic 1.15.2+", "Declarative database schema evolution and automated version tracking"],
        ["Node.js / NPM", "Node.js v20.x LTS, NPM v10.x", "Frontend build engine, package management, and TypeScript transpilation"],
        ["React Framework", "React 18.3.1, TypeScript 5.5+", "Component-based SPA, strict static typing, and virtual DOM diffing"],
        ["Frontend Bundler", "Vite 5.4.0+", "Next-generation frontend tooling with instant HMR and Rollup optimization"],
        ["CSS Framework", "Tailwind CSS v3.4.0+", "Utility-first responsive styling and design system tokens"],
        ["AI Inference SDK", "Groq Python SDK v0.11.0+", "Ultra-fast multimodal vision and text inference integration"],
        ["Media Processing", "Pillow 10.1.0, pillow-heif", "Image format sanitization, EXIF stripping, and aspect-ratio resizing"],
    ]
    add_table(doc, sw_headers, sw_data, col_widths=[1.4, 1.8, 3.4])

    add_heading_2(doc, "5.3 Development Environment Setup")
    add_body(doc, "The local development environment is initialized within an isolated Python virtual environment (.venv) to prevent cross-project dependency pollution. Visual Studio Code is configured with Ruff for linting and code formatting, Mypy for static type checking, and ESLint/Prettier for frontend code hygiene. Git is configured with strict .gitignore rules ensuring that environment files (.env), secret keys, build artifacts, and uploaded media are barred from version control.")

    add_heading_2(doc, "5.4 Frontend Tooling and Build Configuration")
    add_body(doc, "The frontend build pipeline is orchestrated by Vite (vite.config.ts). During local development, Vite provides a built-in reverse proxy configured to forward all /api requests to http://127.0.0.1:8000, eliminating browser CORS restrictions on localhost. The build pipeline integrates vite-plugin-pwa to configure web app manifests, responsive home-screen icons, and Workbox service worker caching for application shell assets, while strictly disabling offline caching for dynamic API responses.")

    add_heading_2(doc, "5.5 Backend Framework Setup and Dependency Graph")
    add_body(doc, "The backend dependency graph is managed via pyproject.toml and requirements.txt. FastAPI is instantiated with customized lifespan hooks that verify database connectivity at boot, configure structured JSON logging, and register centralized exception handlers for AppError, HTTP exceptions, and request validation errors.")

    add_heading_2(doc, "5.6 Relational Database Setup and Connection Pooling")
    add_body(doc, "PostgreSQL connectivity is established using the psycopg v3 binary driver configured with SQLAlchemy's QueuePool. The pool maintains a baseline of five persistent connections with capacity to burst up to ten connections during traffic surges, utilizing a five-second pool timeout to prevent worker starvation.")

    add_heading_2(doc, "5.7 Environment Variables and Configuration Matrix")
    add_body(doc, "All system settings are governed by a centralized Pydantic Settings class (app/core/config.py) that reads from .env files. The system strictly rejects startup if critical variables are missing:")
    
    cfg_headers = ["Variable Name", "Required", "Default / Permitted Values", "Security & Architectural Function"]
    cfg_data = [
        ["DATABASE_URL", "Yes", "postgresql+psycopg://...", "PostgreSQL connection string with credentials and pool parameters"],
        ["JWT_SECRET", "Yes", "Min 32 characters", "Cryptographic key used to sign and verify HS256 authentication tokens"],
        ["GROQ_API_KEY", "Yes", "gsk_...", "API credential for authenticating with Groq LPU inference cloud"],
        ["APP_ENV", "No", "development | production", "Controls debug logging, error verbosity, and security strictness"],
        ["CORS_ORIGINS", "No", "http://localhost:5173", "Comma-separated list of permitted browser origins (e.g. Netlify URL)"],
        ["AUTH_REFRESH_TRANSPORT", "No", "cookie | sessionstorage", "Governs whether refresh tokens are delivered via httpOnly cookie or JSON"],
        ["GROQ_VISION_MODEL", "No", "qwen/qwen3.8-27b", "Specifies the active multimodal vision model identifier"],
        ["GROQ_TEXT_MODEL", "No", "openai/gpt-oss-120b", "Specifies the active text inference model for fallback recipe generation"],
        ["UPLOAD_DIR", "No", "./uploads", "Isolated filesystem directory for storing temporary scan images"],
    ]
    add_table(doc, cfg_headers, cfg_data, col_widths=[1.5, 0.8, 1.8, 2.5])

    add_heading_2(doc, "5.8 Local Development Execution Procedures")
    add_body(doc, "For local Windows evaluation, the repository provides automated batch scripts. Due to Windows PowerShell security policies that restrict executing scripts from the current directory without relative path qualifications, startup must be launched via:")
    add_code_block(doc, "PS C:\\Users\\chara\\Desktop\\Fridge project> .\\start_all.bat", "Executing Local Startup Script via Relative Path in PowerShell")
    add_body(doc, "The start_all.bat script concurrently initializes: (1) local PostgreSQL verification, (2) the FastAPI backend via Uvicorn on http://127.0.0.1:8000, and (3) the Vite frontend dev server on http://localhost:5173.")

    add_heading_2(doc, "5.9 Containerization and Staging Deployment Setup")
    add_body(doc, "For cloud deployment, the backend incorporates a hardened multi-stage Dockerfile (api/Dockerfile) and automated entrypoint script (api/entrypoint.sh). The container runs as an unprivileged user (fridgechef:10001), executes database connectivity checks, automatically applies Alembic migrations (alembic upgrade head), validates seed data schemas, seeds catalogue data, and boots Gunicorn with Uvicorn workers.")

    doc.add_page_break()

    # ==========================================
    # CHAPTER 6: IMPLEMENTATION OF FUNCTIONAL MODULES
    # ==========================================
    add_heading_1(doc, "CHAPTER 6: IMPLEMENTATION OF FUNCTIONAL MODULES")
    
    add_heading_2(doc, "6.1 Module 1: User Registration, Authentication & Session Management")
    add_body(doc, "The authentication module (app/api/routes/auth.py, app/services/auth.py) governs user identity, credential security, and session lifecycle. Registration accepts an email, password, and display name, validating email syntax and enforcing a minimum password length of eight characters. Passwords are cryptographically hashed using bcrypt with an industry-standard cost factor of 12. Duplicate email registrations are rejected with a standardized 409 CONFLICT error envelope.")
    add_body(doc, "Upon authentication (POST /api/v1/auth/login), the server issues a short-lived JSON Web Token (JWT) access token containing user_id and expiration timestamps (60 minutes). The access token is delivered in the JSON payload and held strictly in client JavaScript memory. Concurrently, a cryptographically secure 32-byte refresh token is generated, hashed using SHA-256, and stored in the refresh_tokens table. In the standard deployment configuration, the refresh token is set as an httpOnly, Secure, SameSite=Lax cookie alongside a csrf_token cookie. Token rotation is strictly enforced: every call to POST /api/v1/auth/refresh revokes the existing refresh token and generates a new pair.")

    add_heading_2(doc, "6.2 Module 2: User Onboarding and Dietary Preferences Management")
    add_body(doc, "Following registration, users are routed to the onboarding interface (features/onboarding/Onboarding.tsx) to establish their household profile. The preferences module (app/db/models/auth.py: UserPreference) captures dietary classifications (Vegetarian, Non-Vegetarian, Vegan, Eggetarian, Jain), household member headcount (1 to 10), culinary regional preferences (North Indian, South Indian, Continental), and an array of allergen constraints (e.g., peanuts, gluten, dairy, shellfish).")
    add_body(doc, "Preferences are persisted in the user_preferences table linked to user_id via a unique foreign key constraint. The preference payload directly modulates downstream recommendation algorithms: recipes containing user-flagged allergens are unconditionally purged from recommendation candidate sets.")

    add_heading_2(doc, "6.3 Module 3: Food Inventory and Item Lifecycle Management")
    add_body(doc, "The inventory module (app/api/routes/inventory.py, app/services/inventory.py) is the central state repository of the application. It manages the full lifecycle of domestic ingredients across creation, inspection, quantity updating, consumption logging, and waste tracking. Each inventory entry is represented by an InventoryItem record linked to user_id and canonical ingredient_id.")
    add_body(doc, "The model records quantity (Decimal), unit (enum: gram, kg, ml, liter, piece), storage_location (enum: fridge, freezer, pantry), purchase_date, and expiry_date. Users can perform granular edits or log cooking events (POST /api/v1/inventory/consume) which decrement quantities and record entries in the cooking_events table. If an ingredient spoils, users log it via POST /api/v1/inventory/waste, creating an entry in waste_logs to track household spoilage metrics.")

    add_heading_2(doc, "6.4 Module 4: AI-Assisted Image Ingestion & Vision Scanning Workflow")
    add_body(doc, "The vision ingestion pipeline (app/api/routes/scans.py, app/llm/vision.py) empowers users to digitize their physical refrigerator contents in seconds. The operational workflow is visualized in Figure 6.1:")
    
    add_figure(doc, "report_assets/fig_6_1_flowchart_scan.png", "Figure 6.1: AI Vision Ingestion and Candidate Verification Flowchart", width_inches=5.8)

    add_body(doc, "When a user captures a shelf photograph, the client transmits a multipart/form-data payload to POST /api/v1/scans. The backend media pipeline validates the MIME type (JPEG, PNG, HEIC), rejects files exceeding 8 MB, strips all privacy-sensitive EXIF metadata using Pillow, and resizes large images to a maximum dimension of 1600 pixels while maintaining aspect ratio.")
    add_body(doc, "The sanitized image buffer is base64-encoded and dispatched to Groq's Qwen 3.8-27B multimodal model accompanied by a system prompt enforcing a strict JSON schema output. The prompt instructs the model to detect food items, estimate coarse integer/decimal quantities, suggest storage locations, and assign a confidence tag (high, medium, low). If the API call fails or times out (20-second hard ceiling), the backend catches the exception and returns a graceful fallback error envelope allowing manual ingredient addition.")

    add_heading_2(doc, "6.5 Module 5: Canonical Ingredient Catalogue Identification & Normalization")
    add_body(doc, "A critical technical innovation of FridgeChef AI is canonical ingredient normalization. Raw vision models output arbitrary, informal text labels (e.g., 'fresh green lettuce head', 'roma tomatoes', 'chopped onion'). If inserted directly into the database, these unstructured strings would break recipe matching, prevent relational joins, and cause duplicate inventory entries.")
    add_body(doc, "To solve this, the application maintains a pre-seeded canonical catalogue (data/ingredients.json) in the ingredients table. Each record defines a standardized canonical_id (e.g., 'lettuce', 'tomato', 'onion'), category enum, and alternative phonetic alias names. During scan ingestion, the backend's canonical resolution engine executes a two-pass matching algorithm: (1) exact case-insensitive match against canonical IDs and alternative names, and (2) Levenshtein string distance fuzzy matching. If a detected label cannot be mapped, it is flagged as 'unknown' and the user is prompted to select a canonical equivalent on the verification screen, ensuring that unmapped items cannot corrupt database referential integrity.")

    add_heading_2(doc, "6.6 Module 6: Freshness Calculation, Shelf-Life Modeling & Alerting")
    add_body(doc, "Freshness tracking operates entirely deterministically without relying on unpredictable AI estimations. The shelf_life table establishes standard storage durability metrics (pantry_days, fridge_days, freezer_days) for every canonical ingredient.")
    add_body(doc, "When an item is added to inventory, the system calculates expiry_date by adding the appropriate storage duration to purchase_date. During dashboard retrieval, the server evaluates the temporal decay delta: days_remaining = (expiry_date - current_date).days. Items are dynamically classified into four standardized freshness tiers: EXPIRED (days_remaining <= 0), USE_IMMEDIATELY (days_remaining <= 1), EXPIRING_SOON (days_remaining <= 3), and FRESH (days_remaining > 3), surfacing high-visibility warning badges on the user dashboard.")

    add_heading_2(doc, "6.7 Module 7: Recipe Discovery and Recommendation Engine")
    add_body(doc, "The recipe recommendation engine (app/services/recommendations.py) transforms domestic inventory visibility into culinary action. Rather than querying third-party APIs on every page load, the system maintains a rich catalogue of curated recipes (data/recipes.json) seeded in the recipes and recipe_ingredients tables.")
    
    add_figure(doc, "report_assets/fig_6_2_flowchart_recipe.png", "Figure 6.2: Multi-Factor Deterministic Recipe Ranking Execution Flowchart", width_inches=5.8)

    add_body(doc, "As shown in Figure 6.2, when a user accesses recommendations, the engine evaluates available inventory against all compatible recipes. The algorithm computes a composite score across five weighted vectors: Ingredient Coverage (w=0.35), Expiration Urgency (w=0.30), Quantity Fit (w=0.15), User Preference Alignment (w=0.10), and Cook Time Fit (w=0.10). Recipes are ranked in descending order, explicitly annotating which ingredients the user possesses and which are missing.")

    add_heading_2(doc, "6.8 Module 8: Lookahead Weekly Meal Planning")
    add_body(doc, "The meal planning module (app/api/routes/meal_plans.py) provides a structured 7-day calendar interface. Users can schedule recipes across three daily slots (breakfast, lunch, dinner) with configurable serving sizes. The meal plan is backed by the meal_plans table linked to user_id and recipe_id. The system includes a greedy-lookahead optimization algorithm that automatically suggests a 7-day meal schedule configured to exhaust items in the order of their predicted expiration dates.")

    add_heading_2(doc, "6.9 Module 9: Automated Shopping List Formulation & Gap Analysis")
    add_body(doc, "The shopping list module (app/api/routes/shopping.py) eliminates manual grocery list compilation. When triggered via POST /api/v1/shopping-list/generate, the engine performs a complete gap analysis: it aggregates all ingredients required across scheduled meal plans for the upcoming week, aggregates the quantities of those same ingredients currently in the user's active inventory, and calculates the net deficit: required_quantity - available_quantity.")
    add_body(doc, "Any ingredient exhibiting a positive deficit is automatically inserted into the shopping_list table. Users can manually add custom items, adjust quantities, and check off items while shopping in retail stores.")

    add_heading_2(doc, "6.10 Module 10: Multi-Tier Resilient Error Handling & Fallback System")
    add_body(doc, "The error handling architecture guarantees high system resilience. All backend exceptions inherit from a base AppError class and are serialized into a standardized error envelope containing code, message, details, and unique request_id. If the external Groq AI inference service experiences rate limits or network outages, the backend catches the timeout and gracefully returns a 503 SERVICE_UNAVAILABLE envelope. The frontend React Query client catches this envelope and dynamically renders an informative offline banner (as documented in Section 8), allowing the user to seamlessly proceed with manual entry without crashing the application shell.")

    doc.add_page_break()

    # ==========================================
    # CHAPTER 7: BUSINESS LOGIC, ALGORITHMIC FORMULATIONS, AND CODE
    # ==========================================
    add_heading_1(doc, "CHAPTER 7: BUSINESS LOGIC, ALGORITHMIC FORMULATIONS, AND CODE")
    
    add_heading_2(doc, "7.1 Standardized API Envelope Architecture")
    add_body(doc, "In strict adherence to PRD Section 11, all API responses adhere to an immutable envelope contract. Successful collection responses return an items array with pagination cursors, while error responses serialize to:")
    add_code_block(doc, 
"""{
  "error": {
    "code": "CANONICAL_ID_REQUIRED",
    "message": "Item requires a valid canonical ingredient ID.",
    "details": null,
    "request_id": "c9bf9e57-1685-4c89-bafb-ff5af830be8a"
  }
}""", "Standardized Error Envelope Contract (app/core/errors.py)")

    add_heading_2(doc, "7.2 Dynamic API Base URL Client Resolution")
    add_body(doc, "The frontend API client (web/src/api/client.ts) is architectured to decouple static edge hosting on Netlify from the backend API host. The base URL is resolved dynamically via Vite environment variables:")
    add_code_block(doc,
"""const API_BASE = import.meta.env.VITE_API_BASE_URL || '/api/v1';""",
    "Dynamic API Base URL Resolution (web/src/api/client.ts: Line 4)")
    
    add_figure(doc, "report_assets/fig_7_1_deployment.png", "Figure 7.1: Decoupled Production Deployment Topology (Netlify, Render, Neon)", width_inches=6.0)

    add_body(doc, "As illustrated in Figure 7.1, during local development Vite proxies /api to http://127.0.0.1:8000. In production on Netlify, setting VITE_API_BASE_URL=https://fridgechef-api.onrender.com/api/v1 compiles the absolute backend destination into the static bundle, while the Render backend validates the incoming Netlify origin via CORS_ORIGINS.")

    add_heading_2(doc, "7.3 Authentication and Token Lifecycle Logic")
    add_body(doc, "Authentication logic (app/services/auth.py) guarantees secure credential hashing and token generation. The login implementation verifies password hashes and enforces IP/email sliding-window rate limiting:")
    add_code_block(doc,
"""def login_user(db: Session, request: UserLoginRequest, client_ip: str, response: Response) -> TokenResponse:
    settings = get_settings()
    ip_key = f"ip:{client_ip}"
    email_key = f"email:{request.email.lower()}"
    
    login_rate_limiter.check_and_record(ip_key)
    login_rate_limiter.check_and_record(email_key)
    
    user = db.query(User).filter(func.lower(User.email) == request.email.lower(), User.deleted_at.is_(None)).first()
    if not user or not verify_password(request.password, user.password_hash):
        raise AppError(code="INVALID_CREDENTIALS", message="Invalid email or password.", status_code=401)
        
    login_rate_limiter.reset(ip_key)
    login_rate_limiter.reset(email_key)
    
    access_token = create_access_token(user.id, user.email)
    raw_refresh_token = create_refresh_token()
    token_record = RefreshToken(user_id=user.id, token_hash=hash_token(raw_refresh_token), expires_at=get_refresh_token_expiry())
    db.add(token_record)
    db.commit()
    
    csrf_token = create_csrf_token()
    set_auth_cookies(response, raw_refresh_token, csrf_token)
    return TokenResponse(user=UserBriefResponse.model_validate(user), access_token=access_token, token_type="bearer", expires_in=3600)""",
    "User Login and Token Issuance Implementation (app/services/auth.py)")

    add_heading_2(doc, "7.4 Deterministic Freshness Tracking Formulas")
    add_body(doc, "Freshness tracking enforces mathematical determinism per PRD Section 8.1. For any active inventory item i, the remaining shelf life delta delta_t is computed as:")
    add_code_block(doc,
"""delta_t = (expiry_date - current_date).days

if delta_t <= 0:
    freshness_status = "EXPIRED"
elif delta_t <= 1:
    freshness_status = "USE_IMMEDIATELY"
elif delta_t <= 3:
    freshness_status = "EXPIRING_SOON"
else:
    freshness_status = "FRESH" """, "Deterministic Shelf-Life Classification Formula")
    
    tier_headers = ["Freshness Tier", "Threshold Formula", "Visual Indicator", "System Behavior"]
    tier_data = [
        ["EXPIRED", "delta_t <= 0 days", "Red Badge (#EF4444)", "Item excluded from recipe matching; prompted to log waste"],
        ["USE_IMMEDIATELY", "delta_t <= 1 day", "Amber/Orange (#F97316)", "Maximized urgency score (1.0) in recipe recommendation ranking"],
        ["EXPIRING_SOON", "1 < delta_t <= 3 days", "Yellow Badge (#F59E0B)", "High urgency score (0.75) in recipe recommendation ranking"],
        ["FRESH", "delta_t > 3 days", "Green Badge (#10B981)", "Standard baseline urgency score (0.25); optimal storage state"],
    ]
    add_table(doc, tier_headers, tier_data, col_widths=[1.5, 1.5, 1.5, 2.0])

    add_heading_2(doc, "7.5 Multi-Factor Deterministic Recipe Ranking Algorithm")
    add_body(doc, "Recipe recommendation uses a weighted composite objective function (PRD Section 8.2). For recipe r and user inventory I:")
    add_code_block(doc,
"""Score(r) = w_cov * S_coverage + w_urg * S_urgency + w_qty * S_quantity + w_pref * S_pref + w_time * S_time

Where:
w_cov  = 0.35  (Proportion of recipe ingredients present in user fridge)
w_urg  = 0.30  (Urgency of ingredients present: max(urgency of items used))
w_qty  = 0.15  (Ratio of available quantity to required quantity)
w_pref = 0.10  (Bonus for matching user preferred cuisines and dietary type)
w_time = 0.10  (Penalty for recipes exceeding preferred preparation time)""",
    "Deterministic Recipe Ranking Objective Function")

    add_heading_2(doc, "7.6 Deterministic Greedy-Lookahead Meal Planning Engine")
    add_body(doc, "The weekly meal planner executes a greedy lookahead algorithm (PRD Section 8.6) over a 7-day planning window. For each day d in [1..7] and slot s in [Breakfast, Lunch, Dinner], the engine selects candidate recipe r* that maximizes Score(r) while consuming the maximum quantity of ingredients where delta_t <= d + 1. Upon assigning r*, inventory stock quantities are temporarily decremented in simulation to reflect consumption, preventing the planner from double-counting ingredients.")

    add_heading_2(doc, "7.7 Two-Stage Vision Inference and Verification Pipeline")
    add_body(doc, "Vision scanning (app/llm/vision.py) coordinates base64 encoding and schema-enforced prompt transmission to the Groq Qwen 3.8-27B model:")
    add_code_block(doc,
"""async def analyze_fridge_image(image_bytes: bytes) -> list[CandidateItem]:
    client = AsyncGroq(api_key=settings.GROQ_API_KEY, timeout=settings.GROQ_TIMEOUT_SECONDS)
    base64_img = base64.b64encode(image_bytes).decode("utf-8")
    
    completion = await client.chat.completions.create(
        model=settings.GROQ_VISION_MODEL,
        messages=[
            {"role": "system", "content": INGREDIENT_EXTRACTION_SYSTEM_PROMPT},
            {"role": "user", "content": [
                {"type": "text", "text": "Extract all identifiable culinary ingredients from this fridge image."},
                {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{base64_img}"}}
            ]}
        ],
        response_format={"type": "json_object"},
        temperature=0.1
    )
    return parse_and_validate_candidates(completion.choices[0].message.content)""",
    "Asynchronous Vision Ingestion with Timeout Enforcement (app/llm/vision.py)")

    add_heading_2(doc, "7.8 Canonical Ingredient Catalogue Seed Consistency")
    add_body(doc, "To prevent referential integrity defects—such as the historical 'Lettuce' defect where detection succeeded but database commit failed—the catalogue seed pipeline enforces strict schema validation via scripts/validate_data.py prior to seeding:")
    add_code_block(doc,
"""def validate_ingredient_catalogue():
    with open("data/ingredients.json") as f:
        ingredients = json.load(f)
    with open("data/shelf_life.json") as f:
        shelf_life = json.load(f)
        
    canonical_ids = {item["canonical_id"] for item in ingredients}
    shelf_ids = {item["canonical_id"] for item in shelf_life}
    
    missing_shelf = canonical_ids - shelf_ids
    if missing_shelf:
        raise ValueError(f"Referential integrity failure: Ingredients {missing_shelf} missing shelf life entries!")""",
    "Catalogue Referential Integrity Validation (scripts/validate_data.py)")

    add_heading_2(doc, "7.9 Database Migrations and Seeding Automation")
    add_body(doc, "Database schema evolution is managed via Alembic. Container boot executes alembic upgrade head followed by python scripts/seed.py, which idempotently inserts ingredients, shelf lives, and curated recipes using ON CONFLICT (canonical_id) DO UPDATE semantics.")

    add_heading_2(doc, "7.10 Sliding-Window Rate Limiting Engine")
    add_body(doc, "To satisfy PRD NFR-022 (200 requests/minute per client IP), an in-memory sliding-window log rate limiter (app/core/ratelimit.py) records request timestamps within a 60-second window, purging expired timestamps and rejecting requests exceeding the threshold with HTTP 429 RATE_LIMIT_EXCEEDED.")

    doc.add_page_break()

    # ==========================================
    # CHAPTER 8: OUTPUT SCREENS AND USER INTERFACE
    # ==========================================
    add_heading_1(doc, "CHAPTER 8: OUTPUT SCREENS AND USER INTERFACE")
    
    add_heading_2(doc, "8.1 Navigation Architecture and User Interface Hierarchy")
    add_body(doc, "The user interface is designed following mobile-first responsive principles, ensuring seamless usability across viewport widths from 360px (mobile handsets) to 1920px (desktop monitors). The interface hierarchy is governed by a persistent bottom navigation bar on mobile viewports and a sleek top navigation header on desktop viewports, exposing four primary tabs: Dashboard, Inventory, Scan (Camera), and Recipes/Planning.")

    add_heading_2(doc, "8.2 Presentation of Core Application Screens")
    add_body(doc, "The following sections document the operational screens of FridgeChef AI, incorporating actual application screenshots, user interaction descriptions, and expected system outputs.")

    add_figure(doc, "report_assets/screenshot_hero.png", "Figure 8.1: Application Landing and Hero Showcase Interface", width_inches=4.8)
    add_body(doc, "Figure 8.1 showcases the responsive landing interface. Users are introduced to the core value propositions: camera-based ingredient scanning, freshness tracking, and AI-assisted zero-waste cooking. Action buttons direct users to Login or Register.")

    add_figure(doc, "report_assets/screenshot_fridge_input.png", "Figure 8.2: Actual Domestic Refrigerator Photograph Ingested for Testing", width_inches=4.8)
    add_body(doc, "Figure 8.2 illustrates a real-world domestic refrigerator crisper drawer photograph utilized during empirical system validation. The image contains diverse vegetables including leafy lettuce, vine tomatoes, carrots, cucumbers, and cauliflower.")

    add_figure(doc, "report_assets/screenshot_scan_screen.png", "Figure 8.3: Camera Capture and Image Ingestion Screen (with Fallback Error Banner)", width_inches=5.2)
    add_body(doc, "Figure 8.3 captures the scan camera view (features/scan/ScanCamera.tsx). When third-party AI vision services experience model deprecations or connectivity interruptions, the system renders an informative red alert: 'AI vision recognition is temporarily unavailable. You can add items manually below', demonstrating graceful degradation.")

    add_figure(doc, "report_assets/screenshot_verify_candidates.png", "Figure 8.4: Candidate Ingredient Verification Screen Demonstrating Canonical Mapping", width_inches=5.2)
    add_body(doc, "Figure 8.4 displays the candidate verification screen (features/scan/VerifyCandidates.tsx). Detected items are presented with checkboxes, editable quantity fields, storage dropdowns, and confidence tags. In this instance, 'Lettuce' is successfully identified, and the red alert highlights the historical canonical ID validation requirement prior to catalogue database remediation.")

    add_figure(doc, "report_assets/screenshot_recipe_recommendations.png", "Figure 8.5: Deterministic Recipe Recommendations Screen Displaying Offline Mode Notice", width_inches=5.2)
    add_body(doc, "Figure 8.5 exhibits the recipe recommendations interface (features/recommendations/RecommendationsList.tsx). The view presents regional filter chips (All, <= 30 mins, North Indian, South Indian) and an alert banner indicating 'Curated recipes only. AI generator is currently in offline mode', confirming that curated database recipes remain fully accessible even during external LLM outages.")

    add_figure(doc, "report_assets/screenshot_terminal_powershell.png", "Figure 8.6: Windows PowerShell Terminal Execution Output Diagnosing Script Command Precedence", width_inches=5.4)
    add_body(doc, "Figure 8.6 documents the local development command-line interface. The terminal illustrates the PowerShell command precedence error encountered when typing start_all.bat and the corresponding suggestion instructing the developer to execute .\\start_all.bat.")

    doc.add_page_break()

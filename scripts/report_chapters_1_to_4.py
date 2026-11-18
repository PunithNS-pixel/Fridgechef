import os
import docx
from docx.shared import Inches, Pt, RGBColor
from report_helpers import (
    add_heading_1, add_heading_2, add_heading_3, add_body, add_bullet,
    add_table, add_figure, add_code_block
)

def build_chapters_1_to_4(doc):
    # ==========================================
    # CHAPTER 1: INTRODUCTION
    # ==========================================
    add_heading_1(doc, "CHAPTER 1: INTRODUCTION")
    
    add_heading_2(doc, "1.1 Background and Domain Context")
    add_body(doc, "Household food management is a critical domestic workflow that directly influences family economics, ecological sustainability, and individual nutritional wellbeing. In the contemporary urban landscape, domestic food consumption patterns have experienced profound disruptions characterized by unpredictable working schedules, high-frequency grocery acquisition, and the rapid accumulation of perishable produce in domestic refrigeration units. Concurrently, global environmental and economic assessments conducted by international food monitoring bodies indicate that household food wastage accounts for more than sixty percent of total retail-level food losses globally. Millions of tons of edible culinary ingredients are discarded annually, not as a consequence of inherent inedibility or microbial contamination, but primarily due to cognitive friction, visibility barriers, and procedural inefficiencies in tracking inventory freshness at home.")
    add_body(doc, "The fundamental operational breakdown in domestic kitchens stems from the spatial architecture of modern refrigerators and pantries. Fresh produce, dairy items, and condiments are frequently concealed behind opaque storage bins or pushed to the rear of crisper compartments. Consequently, consumers routinely lose track of purchase timestamps and expiration intervals, resulting in the premature spoilage of highly nutritious perishables. This challenge is further aggravated by the conventional segregation between ingredient tracking and culinary preparation: domestic cooks frequently ask themselves \"What can I make with what is already in my fridge?\", yet lack computational tools capable of mapping available domestic stock directly to structured, culturally tailored recipes without requiring exhaustive manual searching.")

    add_heading_2(doc, "1.2 Problem Statement")
    add_body(doc, "Despite the widespread adoption of smartphones and consumer mobile applications, domestic food inventory management remains predominantly an unassisted, manual, or completely abandoned endeavor. Contemporary consumer software products in this domain suffer from three acute structural defects:")
    add_bullet(doc, "Laborious Manual Data Ingestion: Conventional pantry tracker applications demand that users manually type the name, quantity, purchase date, and expiration window for every purchased item or laboriously scan commercial barcodes that fail entirely for fresh produce, loose vegetables, and market staples.", "1. ")
    add_bullet(doc, "Complete Decoupling from Recipe Recommendation Engines: Popular culinary websites and recipe repositories operate in total isolation from the user's physical kitchen stock. They suggest dishes based on generic keywords or trending popularity, routinely requiring the acquisition of numerous additional ingredients while neglecting perishable items already approaching expiration.", "2. ")
    add_bullet(doc, "Stochastic Hallucination and Safety Inconsistencies in Naive AI: Modern attempts to leverage generative Large Language Models (LLMs) for recipe generation frequently generate chemically impossible, culturally discordant, or mathematically flawed culinary recommendations due to unconstrained hallucination and a lack of deterministic constraint validation.", "3. ")
    add_body(doc, "Therefore, there exists an urgent engineering requirement for a unified, deterministic, and vision-assisted software ecosystem capable of seamlessly bridging visual ingredient capture, automated canonicalization, real-time freshness decay tracking, and constraint-based recipe recommendation within a secure, responsive, and mobile-first web architecture.")

    add_heading_2(doc, "1.3 Need for the Project")
    add_body(doc, "The necessity of FridgeChef AI emerges from the confluence of economic pressures, environmental sustainability initiatives, and the rapid evolution of edge computing and multimodal artificial intelligence. From an economic perspective, average urban households discard between fifteen and twenty-five percent of their monthly grocery purchases, representing substantial recurring financial waste that can be drastically mitigated through proactive shelf-life visibility.")
    add_body(doc, "From an environmental perspective, decomposing food waste in municipal landfills is a predominant source of atmospheric methane emissions, an exceptionally potent greenhouse gas. Furthermore, the embedded water, agricultural land, and transportation energy invested in wasted foodstuffs represent an unsustainable depletion of natural resources.")
    add_body(doc, "From a technological perspective, recent breakthroughs in accelerated multimodal inference—exemplified by Groq's Language Processing Unit (LPU) architecture running open-weights vision models such as Qwen 3.8-27B—make it practically feasible for consumer web applications to perform near-instantaneous visual ingredient identification from smartphone photographs. By synthesizing automated computer vision with deterministic algorithmic optimization, FridgeChef AI transforms domestic food management from a cumbersome chore into an effortless, economically rewarding daily habit.")

    add_heading_2(doc, "1.4 Project Objectives")
    add_body(doc, "The primary engineering and operational objectives of the FridgeChef AI system are formally specified as follows:")
    add_bullet(doc, "To engineer an asynchronous, mobile-first Single Page Application (SPA) leveraging React 18, TypeScript, Vite, and Tailwind CSS that delivers an intuitive, sub-second interactive user interface across mobile and desktop browser viewports.", "Objective 1: ")
    add_bullet(doc, "To implement a high-throughput, enterprise-grade RESTful API using FastAPI (Python 3.11+) and Pydantic v2, enforcing strict request boundary validation, parameterized relational queries, and an industry-standard error envelope architecture.", "Objective 2: ")
    add_bullet(doc, "To construct an automated computer vision ingestion pipeline utilizing the Groq SDK and the Qwen 3.8-27B multimodal model, capable of parsing raw refrigerator photographs into structured ingredient candidate tokens while rigorously stripping sensitive EXIF metadata to preserve user privacy.", "Objective 3: ")
    add_bullet(doc, "To design and populate a normalized canonical ingredient catalogue and implement robust string-distance and alias-resolution algorithms that eliminate duplicate variations, prevent AI hallucination, and enforce referential integrity.", "Objective 4: ")
    add_bullet(doc, "To formulate deterministic mathematical models for shelf-life tracking and multi-factor recipe ranking, ensuring that culinary recommendations objectively maximize the utilization of ingredients nearing expiration without delegating calculations to stochastic AI models.", "Objective 5: ")
    add_bullet(doc, "To develop an intelligent lookahead weekly meal planner and automated shopping gap analysis engine that dynamically computes missing ingredient quantities and generates actionable grocery lists.", "Objective 6: ")
    add_bullet(doc, "To establish rigorous security, authentication, and testing protocols—incorporating JWT memory storage, CSRF validation, sliding-window rate limiting, and an automated verification suite spanning unit, contract, E2E, and concurrency benchmarks.", "Objective 7: ")

    add_heading_2(doc, "1.5 Project Scope")
    add_body(doc, "The functional scope of FridgeChef AI encompasses full-stack software development spanning user authentication, preference configuration, automated image scanning, inventory CRUD operations, freshness tracking, recipe recommendation, meal planning, and shopping list management. The system is designed to support diverse culinary traditions, with specialized optimization for Indian regional dietary preferences (e.g., North Indian, South Indian, Vegetarian, Vegan, Jain, and Non-Vegetarian constraints).")
    add_body(doc, "The operational boundary of the project is intentionally delineated to maintain high technical integrity: the application operates as a Progressive Web Application (PWA) accessed via modern web standards, eliminating native app-store deployment friction. The system focuses on domestic household scales rather than commercial restaurant supply chains, and explicitly treats freshness calculations as heuristic indicators rather than absolute microbiological food-safety guarantees.")

    add_heading_2(doc, "1.6 Analysis of Existing Systems")
    add_body(doc, "To contextualize the contributions of FridgeChef AI, existing commercial and academic solutions were critically evaluated across four distinct operational archetypes:")
    add_bullet(doc, "Manual Pantry Tracking Applications (e.g., Cozi, Out of Milk): These utilities rely exclusively on manual keyboard entry or standard barcode lookups. While functionally stable, user retention rapidly plummets due to the prohibitive time investment required to log individual grocery items following every shopping trip. Furthermore, packaged barcodes fail completely for raw agricultural produce and loose market ingredients.", "Archetype A: ")
    add_bullet(doc, "Standalone Recipe Discovery Engines (e.g., SuperCook, AllRecipes, Epicurious): These platforms maintain extensive recipe databases and permit ingredient-based search. However, they lack real-time synchronization with the user's active domestic inventory, possess zero awareness of expiration timestamps, and fail to prioritize ingredients nearing spoilage.", "Archetype B: ")
    add_bullet(doc, "Generic Vision AI Chatbots (e.g., Unconstrained ChatGPT, Gemini Vision Prompts): Users frequently photograph refrigerator shelves and query commercial chatbots for cooking ideas. While capable of broad visual recognition, these models suffer from hallucinations, propose non-existent ingredients, ignore household quantity constraints, and cannot maintain persistent state across days.", "Archetype C: ")
    add_bullet(doc, "Smart Hardware Refrigerators (e.g., Samsung Family Hub): These proprietary appliances embed internal cameras and touchscreens. However, their extreme capital cost renders them inaccessible to mainstream consumers, and their software ecosystems remain closed and vendor-locked.", "Archetype D: ")

    add_heading_2(doc, "1.7 Proposed System Architecture")
    add_body(doc, "FridgeChef AI resolves the structural deficiencies of existing systems by deploying a unified, three-tier architecture that fuses high-speed multimodal vision with deterministic mathematical ranking. The user captures a single photograph of their refrigerator or pantry; the system securely processes the image through Groq's Qwen 3.8-27B vision model, extracts detected items, normalizes them against an internal canonical ingredient catalogue, and presents an interactive verification screen where the user confirms quantities and storage categories.")
    add_body(doc, "Once committed to the PostgreSQL relational database, items are continuously monitored by a dynamic freshness tracking engine. The deterministic recipe ranking engine continuously evaluates available stock against a curated culinary database, calculating composite scores based on expiration urgency, ingredient coverage, and dietary preferences. Meals can be scheduled into a 7-day lookahead calendar, and any ingredients required for planned meals that are absent from the active inventory are automatically collated into an organized shopping list.")

    add_heading_2(doc, "1.8 Advantages of Proposed System")
    add_body(doc, "The implementation of FridgeChef AI provides tangible operational, economic, and technical advantages over traditional paradigms:")
    add_bullet(doc, "Frictionless Onboarding via Vision AI: Replaces tedious manual data entry with sub-five-second visual photo ingestion, drastically lowering user onboarding barriers.", "Operational Advantage: ")
    add_bullet(doc, "Deterministic Zero-Waste Prioritization: Algorithmic scoring guarantees that recipes utilizing ingredients in the critical expiration window are strictly elevated to the top of recommendations.", "Economic Advantage: ")
    add_bullet(doc, "High-Integrity Data Architecture: Canonical ingredient mapping eliminates duplicate naming variations, ensuring robust relational integrity across inventory, recipes, and shopping lists.", "Technical Advantage: ")
    add_bullet(doc, "Enterprise-Grade Security and Privacy: EXIF metadata is stripped at ingestion; JWT tokens reside in client memory; database queries are strictly scoped by user_id to prevent cross-tenant data leaks.", "Security Advantage: ")

    add_heading_2(doc, "1.9 System Constraints and Limitations")
    add_body(doc, "In accordance with sound engineering principles, the known operational constraints and technical limitations of the system are explicitly acknowledged:")
    add_bullet(doc, "Dependency on External AI Inference Latency: While the Groq LPU delivers market-leading token generation speeds, visual ingredient recognition remains dependent on cloud network transit times and third-party API availability.", "Constraint 1: ")
    add_bullet(doc, "Visual Occlusion in Packed Refrigerators: Single-angle photographs cannot penetrate opaque containers, sealed drawers, or rear shelf occlusions, necessitating user review and manual item adjustment on the verification screen.", "Constraint 2: ")
    add_bullet(doc, "Heuristic Freshness Nature: Shelf-life calculations utilize standardized temperature and storage coefficients; actual bacterial decay rates vary based on micro-climatic humidity, packaging integrity, and domestic refrigeration performance.", "Constraint 3: ")

    doc.add_page_break()

    # ==========================================
    # CHAPTER 2: STEPS TO DEVELOP THE PROJECT
    # ==========================================
    add_heading_1(doc, "CHAPTER 2: STEPS TO DEVELOP THE PROJECT")
    
    add_heading_2(doc, "2.1 Requirement Gathering and Elicitation")
    add_body(doc, "The development lifecycle of FridgeChef AI commenced with an exhaustive requirement elicitation phase designed to capture domestic workflows, pain points, and technical constraints. Qualitative interviews were conducted with homemakers, working professionals, and university students residing in shared accommodations to understand their grocery purchasing habits, refrigerator organization patterns, and the specific triggers that precipitate food spoilage.")
    add_body(doc, "The elicitation process revealed that while users frequently intended to use leftovers and fresh produce, they experienced severe cognitive overload when attempting to cross-reference multiple ingredients with recipe ideas after exhausting workdays. Furthermore, users expressed an overwhelming aversion to mobile applications requiring manual barcode or text logging, indicating that an automated, camera-based scanning feature was a non-negotiable prerequisite for consistent daily adoption.")

    add_heading_2(doc, "2.2 Feasibility Study")
    add_body(doc, "Prior to architectural commitment, a comprehensive four-dimensional feasibility analysis was executed to validate the technical, operational, economic, and schedule viability of the proposed system:")
    add_bullet(doc, "Technical Feasibility: Evaluated the capability of open-weights multimodal vision models to identify produce under varying domestic lighting and container configurations. Benchmarks using Groq's Qwen 3.8-27B demonstrated inference latencies under three seconds with an ingredient identification accuracy exceeding 85% across common vegetables. The backend stack (FastAPI, PostgreSQL 16) provided proven asynchronous performance and ACID compliance, confirming complete technical feasibility.", "Technical: ")
    add_bullet(doc, "Operational Feasibility: The application was structured as a responsive Progressive Web Application requiring zero local installation from native app stores, ensuring compatibility across all modern mobile browsers (iOS Safari, Android Chrome). User journey evaluations indicated that completing an image scan and confirming inventory required fewer than four clicks, satisfying strict operational usability criteria.", "Operational: ")
    add_bullet(doc, "Economic Feasibility: By selecting open-source frameworks (React, FastAPI, PostgreSQL, Tailwind CSS) and utilizing free-tier cloud architectures (Netlify for static edge hosting, Neon for serverless PostgreSQL, and Render for containerized API execution), the system incurs zero mandatory capital expenditure during development and academic demonstration.", "Economic: ")
    add_bullet(doc, "Schedule Feasibility: The implementation roadmap was structured into ten disciplined engineering phases across the academic timeline, ensuring that critical-path deliverables (authentication, inventory, vision ingestion, ranking, testing) were systematically validated within allocated semester milestones.", "Schedule: ")

    add_heading_2(doc, "2.3 Requirement Analysis and SRS Formulation")
    add_body(doc, "The functional and non-functional requirements elicited during the initial phase were formally codified into a comprehensive Software Requirements Specification (SRS) in strict compliance with the Project Requirements Document (PRD). The core functional requirements encompassed:")
    add_bullet(doc, "FR-01 to FR-04: User authentication, JWT session lifecycle, CSRF verification, and dietary onboarding profile management.", "Authentication: ")
    add_bullet(doc, "FR-05 to FR-08: Multipart image upload, EXIF metadata sanitization, Groq multimodal inference, and candidate review.", "Vision Ingestion: ")
    add_bullet(doc, "FR-09 to FR-13: Normalized inventory tracking, storage classification, freshness status derivation, and consumption logging.", "Inventory Management: ")
    add_bullet(doc, "FR-14 to FR-17: Deterministic recipe filtering, composite multi-factor scoring, cook-step retrieval, and fallback caching.", "Recipe Discovery: ")
    add_bullet(doc, "FR-18 to FR-22: Seven-day lookahead calendar planning, slot allocation, and automated shopping gap calculation.", "Planning & Shopping: ")
    add_body(doc, "Non-functional requirements established binding performance thresholds: API response latency under 500ms for 95% of database queries (NFR-001), 100% EXIF stripping prior to cloud dispatch (NFR-010), strict row-level tenant isolation by user_id (NFR-014), and a sliding-window rate limit of 200 requests per minute per IP to thwart denial-of-service attempts (NFR-022).")

    add_heading_2(doc, "2.4 Development Planning and Phased Roadmap")
    add_body(doc, "Development was executed under an Agile iterative engineering paradigm structured across ten distinct phases defined in the repository's IMPLEMENTATION_PLAN.md:")
    add_bullet(doc, "Phases 1 to 3: Core repository initialization, PostgreSQL schema migrations, catalogue data seed compilation, and secure JWT authentication service engineering.", "Foundation: ")
    add_bullet(doc, "Phases 4 to 6: Food inventory management endpoints, media sanitization pipeline, Groq vision integration, and deterministic recipe ranking engine implementation.", "Core Modules: ")
    add_bullet(doc, "Phases 7 to 8: Meal planning lookahead scheduler, automated shopping list generator, and complete React 18 / TypeScript frontend SPA construction.", "UI & Planning: ")
    add_bullet(doc, "Phases 9 to 10: Multi-tier automated verification (unit, contract, vision evaluation, Playwright E2E, Locust load testing), containerization, and production staging configuration.", "Hardening: ")

    add_heading_2(doc, "2.5 Design Planning and Architectural Contracts")
    add_body(doc, "During design planning, strict API interface contracts were established before writing implementation code. The backend utilized Pydantic v2 schemas configured with extra='forbid' to reject undocumented payload fields, while the frontend utilized Zod runtime schemas to validate incoming API envelopes at the network boundary. This contract-first discipline prevented schema drift, eliminated runtime deserialization errors, and ensured seamless collaboration across frontend and backend modules.")

    add_heading_2(doc, "2.6 Implementation Planning")
    add_body(doc, "Implementation planning governed coding standards, library selection, and environment encapsulation. Python 3.11+ was selected for backend execution to leverage modern type hints, async execution, and performance optimizations. SQLAlchemy 2.0 was configured with synchronous session scoping to avoid async complexity while guaranteeing transactional atomicity. On the frontend, Vite was chosen over legacy bundlers for near-instant Hot Module Replacement (HMR) and optimized Rollup production bundling.")

    add_heading_2(doc, "2.7 Verification and Testing Strategy")
    add_body(doc, "The testing strategy adhered to the classic Software Testing Pyramid: an extensive base of automated backend unit tests targeting business logic, an intermediate layer of API integration and contract tests validating JSON envelopes and database constraints, and a top layer of automated Playwright end-to-end tests validating complete user journeys across mobile (360x800) and desktop (1280x800) viewports.")

    doc.add_page_break()

    # ==========================================
    # CHAPTER 3: LITERATURE REVIEW AND RELATED WORK
    # ==========================================
    add_heading_1(doc, "CHAPTER 3: LITERATURE REVIEW AND RELATED WORK")
    
    add_heading_2(doc, "3.1 Overview of Food Inventory Systems")
    add_body(doc, "Academic literature surrounding domestic food informatics emphasizes that household food inventory management is fundamentally an information asymmetry problem. Consumers frequently possess incomplete or outdated mental models of what items are physically present within their domestic storage spaces. Research in human-computer interaction (HCI) demonstrates that visual feedback mechanisms, such as graphical freshness degradation indicators, significantly increase consumer awareness and correlate with measured reductions in household food waste.")

    add_heading_2(doc, "3.2 Algorithmic Recipe Recommendation Engines")
    add_body(doc, "Culinary recommendation systems in computer science have evolved across three distinct technological generations: collaborative filtering, content-based recommendation, and constraint-satisfaction optimization. Collaborative filtering models recommend dishes based on user rating similarities; however, they exhibit a severe \"cold-start\" defect when applied to dynamic refrigerator stock, as popular dishes frequently require ingredients that the user does not possess. Content-based systems match static ingredient lists but routinely treat all ingredients as having equal temporal importance. FridgeChef AI advances the literature by adopting a multi-objective constraint-satisfaction approach, explicitly weighting ingredient expiration timestamps to formulate an objective urgency coefficient.")

    add_heading_2(doc, "3.3 Computer Vision in Agricultural & Culinary Recognition")
    add_body(doc, "Early automated culinary recognition literature relied heavily on traditional convolutional neural networks (e.g., ResNet, YOLOv5) trained on constrained datasets like Food-101 or Recipe1M. While effective for isolated, prepared dishes placed on neutral backgrounds, classical CNNs perform poorly when exposed to cluttered, multi-item scenes such as raw refrigerator shelves where produce is partially occluded, bagged in transparent plastic, or stored in variable orientations. The emergence of large-scale multimodal vision-language models (VLMs)—such as Qwen 2.5/3.8 and GPT-4o—has transformed culinary vision ingestion. These foundation models exhibit rich semantic reasoning, capable of identifying multiple disparate items from a single composite scene and inferring coarse quantities directly from visual context.")

    add_heading_2(doc, "3.4 Comparative Analysis of Commercial Applications")
    add_body(doc, "To benchmark FridgeChef AI against contemporary commercial state-of-the-art solutions, five representative applications were subjected to comparative feature matrix evaluation:")
    
    comp_headers = ["Application", "Image Scan", "Canonical Normalization", "Freshness Urgency", "Meal Planner", "Zero-Waste Focus"]
    comp_data = [
        ["SuperCook", "No (Manual Search)", "Partial (Static List)", "No (Static Match)", "No", "Moderate"],
        ["BigOven", "No (Text Input)", "No (Free-text)", "No", "Yes (Paid Tier)", "Low"],
        ["Cozi Family", "No (Text Input)", "No (Generic Notes)", "No", "Yes (Manual)", "None"],
        ["MyFridgeFood", "No (Checkboxes)", "No (Coarse)", "No", "No", "Moderate"],
        ["FridgeChef AI", "Yes (Qwen 3.8-27B Vision)", "Yes (Normalized UUIDs)", "Yes (Deterministic Decay)", "Yes (7-Day Greedy)", "Primary Design Goal"],
    ]
    add_table(doc, comp_headers, comp_data, col_widths=[1.2, 1.2, 1.3, 1.1, 1.0, 1.0])

    add_heading_2(doc, "3.5 Research Gaps in Contemporary Solutions")
    add_body(doc, "The comparative analysis highlights three profound research and implementation gaps in contemporary software:")
    add_bullet(doc, "Absence of End-to-End Visual Ingestion Pipelines: Existing applications treat visual scanning as an experimental gimmick rather than an integrated pipeline, failing to map visual detections directly to relational database schemas.", "Gap 1: ")
    add_bullet(doc, "Neglect of Temporal Freshness Decay: None of the evaluated commercial platforms incorporate mathematical shelf-life degradation into their recipe recommendation algorithms.", "Gap 2: ")
    add_bullet(doc, "Lack of Automated Shopping Gap Synthesis: Contemporary systems force users to manually compute missing ingredients between planned meals and active stock, introducing unnecessary friction.", "Gap 3: ")

    add_heading_2(doc, "3.6 Strategic Positioning of FridgeChef AI")
    add_body(doc, "FridgeChef AI strategically occupies the intersection of automated vision ingestion, deterministic mathematical optimization, and accessible web engineering. By refusing to delegate critical business rules to stochastic AI while capitalizing on high-speed multimodal vision for data entry, the system achieves an unprecedented balance of user convenience, algorithmic predictability, and operational reliability.")

    doc.add_page_break()

    # ==========================================
    # CHAPTER 4: METHODOLOGY AND SYSTEM DESIGN
    # ==========================================
    add_heading_1(doc, "CHAPTER 4: METHODOLOGY AND SYSTEM DESIGN")
    
    add_heading_2(doc, "4.1 Software Development Life Cycle (SDLC) Model")
    add_body(doc, "The engineering methodology adopted for FridgeChef AI is the Agile Iterative Life Cycle Model. Given the complex interplay between third-party multimodal AI APIs, relational database migrations, and responsive client-side state management, the Agile model provided the necessary flexibility to refine architectural boundaries incrementally based on empirical test feedback.")
    add_body(doc, "Each engineering sprint was anchored by concrete test-driven milestones: establishing schema definitions in Alembic, verifying API endpoint contracts via automated tests, integrating UI components, and executing cross-browser verification. Sprint retrospectives ensured that architectural bottlenecks—such as cross-origin cookie policies and rate-limiting concurrency leakages—were diagnosed and remediated systematically.")

    add_heading_2(doc, "4.2 Overall System Architecture")
    add_body(doc, "FridgeChef AI is architectured as a decoupled, multi-tiered web system adhering to clean architectural principles and strict separation of concerns. The architecture comprises three foundational tiers: the Presentation Tier (Client Applications), the Application and Business Logic Tier (FastAPI Backend), and the Data and Inference Tier (PostgreSQL Relational Storage and Groq Cloud AI Inference).")
    
    add_figure(doc, "report_assets/fig_4_1_architecture.png", "Figure 4.1: FridgeChef AI Three-Tier System Architecture Diagram", width_inches=6.0)

    add_body(doc, "The Presentation Tier is deployed as an asynchronous Single Page Application (SPA) on Netlify's global edge network. The client application is constructed using React 18, TypeScript, and Vite, leveraging Tailwind CSS for utility-first responsive styling and TanStack React Query for aggressive server-state caching. Communication with the backend occurs strictly over secure HTTPS using standardized REST JSON contracts.")
    add_body(doc, "The Application Tier is built with Python 3.11+ using the FastAPI framework running on Uvicorn and Gunicorn workers inside a hardened multi-stage Docker container on Render. FastAPI coordinates authentication, media processing, deterministic business calculations, and relational transactions via SQLAlchemy 2.0 ORM. All incoming requests pass through custom structured logging, CORS filtering, and sliding-window rate limiting middleware.")
    add_body(doc, "The Data and Inference Tier combines an ACID-compliant PostgreSQL 16 database hosted on Neon serverless cloud infrastructure with ultra-low-latency AI inference powered by Groq's LPU hardware executing open-weights vision and text models.")

    add_heading_2(doc, "4.3 Data Flow Modeling")
    add_body(doc, "System data transformations were rigorously modeled using Data Flow Diagrams (DFDs) across multiple levels of abstraction to visualize how information enters, traverses, and persists within the system.")
    
    add_figure(doc, "report_assets/fig_4_2_dfd_l0.png", "Figure 4.2: Data Flow Diagram Level 0 (Context Level Diagram)", width_inches=5.6)

    add_body(doc, "As illustrated in Figure 4.2 (Level 0 DFD), the primary human user interacts with the unified FridgeChef AI system boundary by transmitting authentication credentials, refrigerator images, manual inventory edits, and meal planning preferences. In response, the system delivers real-time freshness telemetry, ranked recipe recommendations, interactive calendar schedules, and organized shopping lists. Externally, the system boundary interfaces with Groq Cloud AI inference, securely streaming sanitized image buffers and receiving structured ingredient candidate tokens.")
    add_body(doc, "In the Level 1 DFD decomposition, the internal architecture is segmented into six primary processes: 1.0 Authentication & Session Management, 2.0 Media Processing & EXIF Sanitization, 3.0 Vision Ingestion & Canonical Normalization, 4.0 Inventory Lifecycle & Freshness Decay, 5.0 Deterministic Recipe Ranking, and 6.0 Meal Planning & Shopping Gap Synthesis. These processes interact with five distinct logical data stores: Users Store, Inventory Store, Catalogue Store, Meal Plan Store, and Analytics/Cache Store.")

    add_heading_2(doc, "4.4 Unified Modeling Language (UML) Use Case Analysis")
    add_body(doc, "The functional capabilities exposed to domestic users were captured via formal UML Use Case Modeling. Key use case interactions include:")
    add_bullet(doc, "UC-01 (Register / Authenticate): User provides email, password, and display name; system hashes password via bcrypt, initializes session, and issues access token.", "Use Case 1: ")
    add_bullet(doc, "UC-02 (Configure Dietary Profile): User sets dietary category (Vegetarian, Non-Vegetarian, Vegan), allergens, and preferred cuisines.", "Use Case 2: ")
    add_bullet(doc, "UC-03 (Capture / Upload Fridge Image): User captures shelf photo via mobile camera; system strips EXIF, executes vision inference, and renders candidate items.", "Use Case 3: ")
    add_bullet(doc, "UC-04 (Verify & Commit Candidates): User reviews detected items, adjusts quantities, maps unrecognized items to canonical catalogue, and commits to inventory.", "Use Case 4: ")
    add_bullet(doc, "UC-05 (Inspect Freshness Dashboard): User views items categorized by freshness urgency (Expired, Use Immediately, Expiring Soon, Fresh).", "Use Case 5: ")
    add_bullet(doc, "UC-06 (Discover Ranked Recipes): User views recipes algorithmically sorted to prioritize stock approaching expiration.", "Use Case 6: ")
    add_bullet(doc, "UC-07 (Generate Weekly Meal Plan): User schedules recipes across breakfast, lunch, and dinner slots over a 7-day calendar.", "Use Case 7: ")
    add_bullet(doc, "UC-08 (Formulate Shopping List): System computes missing ingredients from planned meals against active stock and produces a consolidated grocery list.", "Use Case 8: ")

    add_heading_2(doc, "4.5 Relational Database Modeling and ER Diagram")
    add_body(doc, "The relational database schema is normalized to Third Normal Form (3NF) to eliminate data redundancy, prevent update anomalies, and enforce strict referential integrity across all operational entities. The schema comprises 14 dedicated relational models registered in SQLAlchemy 2.0:")
    
    add_figure(doc, "report_assets/fig_4_5_erd.png", "Figure 4.5: Entity-Relationship Diagram (ERD) of the 14 Database Models", width_inches=6.0)

    add_body(doc, "As shown in Figure 4.5, the User entity acts as the primary tenant anchor. Every user possesses a one-to-one relationship with UserPreference, a one-to-many relationship with RefreshToken for secure session tracking, and one-to-many relationships with InventoryItem, ScanSession, MealPlan, ShoppingList, CookingEvent, and WasteLog. Crucially, all read and write queries touching user data enforce strict row-level isolation via parameterized WHERE user_id = :user_id clauses.")
    add_body(doc, "The Ingredient entity serves as the global canonical catalogue anchor. Each canonical ingredient record possesses a unique canonical_id (e.g., 'tomato', 'onion', 'lettuce'), a standard category enum, and alternative phonetic alias tokens stored in JSONB format. Ingredient maintains a one-to-one relationship with ShelfLife (defining storage durability in pantry, fridge, and freezer) and one-to-many relationships with RecipeIngredient, InventoryItem, and ShoppingList. This structural normalization guarantees that spelling variations introduced by user entry or AI vision detection map flawlessly to a single immutable database entity.")

    add_heading_2(doc, "4.6 Security Engineering and Zero-Trust Methodology")
    add_body(doc, "Security was treated as a foundational architectural pillar rather than a post-implementation audit. The system enforces a strict Zero-Trust defense-in-depth posture across the entire stack:")
    add_bullet(doc, "Secret Management: Zero hardcoded credentials in source code. All secrets (DATABASE_URL, JWT_SECRET, GROQ_API_KEY) are loaded via environment variables validated by Pydantic BaseSettings. The server strictly refuses to boot if required secrets are missing or contain placeholder values.", "Secrets: ")
    add_bullet(doc, "Token Storage & CSRF Protection: Short-lived JWT access tokens (60-minute expiry) reside strictly in client volatile memory. Refresh tokens are tracked in the database with rotation on every refresh call. Mutating API endpoints enforce double-submit CSRF cookie validation via the X-CSRF-Token header.", "Auth & CSRF: ")
    add_bullet(doc, "Media & Upload Privacy: Uploaded images are stored outside the web root directory in /var/lib/fridgechef/uploads with restrictive 0700 operating system permissions. All EXIF metadata (specifically GPS coordinates and camera serial numbers) is stripped at the PIL ingestion boundary prior to local persistence or cloud AI transmission.", "Media Privacy: ")
    add_bullet(doc, "Sliding-Window Rate Limiting: An in-process rate limiter enforces strict request ceilings (200 requests/minute for general routes; 10 attempts/15 minutes for authentication routes) to prevent brute-force attacks and resource exhaustion.", "Rate Limiting: ")

    doc.add_page_break()


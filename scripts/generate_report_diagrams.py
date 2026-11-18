import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches

os.makedirs("report_assets", exist_ok=True)

# Common styling
plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
plt.rcParams['axes.edgecolor'] = '#cbd5e1'
plt.rcParams['axes.linewidth'] = 1.2

# 1. System Architecture Diagram
fig, ax = plt.subplots(figsize=(10, 6), dpi=300)
ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.axis('off')

# Background boxes
# Presentation Tier
p_box = patches.FancyBboxPatch((4, 66), 92, 28, boxstyle="round,pad=1", ec="#0284c7", fc="#f0f9ff", lw=1.5)
ax.add_patch(p_box)
ax.text(8, 90, "PRESENTATION TIER (Client Applications)", fontsize=11, fontweight='bold', color="#0369a1")

# Sub-components Presentation
c1 = patches.FancyBboxPatch((6, 70), 26, 17, boxstyle="round,pad=0.5", ec="#38bdf8", fc="#ffffff", lw=1)
ax.add_patch(c1)
ax.text(19, 81, "React 18 SPA", ha='center', fontsize=9, fontweight='bold')
ax.text(19, 75, "TypeScript + Vite\nTailwind CSS v3\nPWA App Shell", ha='center', fontsize=7.5, color="#475569")

c2 = patches.FancyBboxPatch((36, 70), 28, 17, boxstyle="round,pad=0.5", ec="#38bdf8", fc="#ffffff", lw=1)
ax.add_patch(c2)
ax.text(50, 81, "State & Network", ha='center', fontsize=9, fontweight='bold')
ax.text(50, 75, "TanStack React Query\nCustom API Client\nZod Boundary Validation", ha='center', fontsize=7.5, color="#475569")

c3 = patches.FancyBboxPatch((68, 70), 26, 17, boxstyle="round,pad=0.5", ec="#38bdf8", fc="#ffffff", lw=1)
ax.add_patch(c3)
ax.text(81, 81, "Hosting & CDN", ha='center', fontsize=9, fontweight='bold')
ax.text(81, 75, "Netlify Global CDN\nHTTPS / SSL Strict\nStatic Asset Caching", ha='center', fontsize=7.5, color="#475569")

# Application Tier
a_box = patches.FancyBboxPatch((4, 34), 92, 28, boxstyle="round,pad=1", ec="#059669", fc="#ecfdf5", lw=1.5)
ax.add_patch(a_box)
ax.text(8, 58, "APPLICATION & BUSINESS LOGIC TIER (FastAPI Backend)", fontsize=11, fontweight='bold', color="#047857")

m1 = patches.FancyBboxPatch((6, 38), 20, 17, boxstyle="round,pad=0.5", ec="#34d399", fc="#ffffff", lw=1)
ax.add_patch(m1)
ax.text(16, 49, "Core API Routers", ha='center', fontsize=8.5, fontweight='bold')
ax.text(16, 43, "Auth & Tokens\nInventory Service\nScans / Ingestion", ha='center', fontsize=7.5, color="#475569")

m2 = patches.FancyBboxPatch((28, 38), 21, 17, boxstyle="round,pad=0.5", ec="#34d399", fc="#ffffff", lw=1)
ax.add_patch(m2)
ax.text(38.5, 49, "Algorithms Engine", ha='center', fontsize=8.5, fontweight='bold')
ax.text(38.5, 43, "Deterministic Ranking\nGreedy Meal Planner\nFreshness Decay", ha='center', fontsize=7.5, color="#475569")

m3 = patches.FancyBboxPatch((51, 38), 21, 17, boxstyle="round,pad=0.5", ec="#34d399", fc="#ffffff", lw=1)
ax.add_patch(m3)
ax.text(61.5, 49, "AI Ingestion Pipeline", ha='center', fontsize=8.5, fontweight='bold')
ax.text(61.5, 43, "EXIF Stripping\nPIL Re-encoding\nCanonical Matching", ha='center', fontsize=7.5, color="#475569")

m4 = patches.FancyBboxPatch((74, 38), 20, 17, boxstyle="round,pad=0.5", ec="#34d399", fc="#ffffff", lw=1)
ax.add_patch(m4)
ax.text(84, 49, "Security & ORM", ha='center', fontsize=8.5, fontweight='bold')
ax.text(84, 43, "Rate Limiting\nJWT + CSRF Auth\nSQLAlchemy 2.0 ORM", ha='center', fontsize=7.5, color="#475569")

# Data & AI Tier
d_box = patches.FancyBboxPatch((4, 2), 92, 28, boxstyle="round,pad=1", ec="#7c3aed", fc="#faf5ff", lw=1.5)
ax.add_patch(d_box)
ax.text(8, 26, "DATA & INFERENCE TIER (Persistence & AI Cloud)", fontsize=11, fontweight='bold', color="#6d28d9")

d1 = patches.FancyBboxPatch((12, 6), 34, 17, boxstyle="round,pad=0.5", ec="#c084fc", fc="#ffffff", lw=1)
ax.add_patch(d1)
ax.text(29, 17, "Relational Database (PostgreSQL 16)", ha='center', fontsize=8.5, fontweight='bold')
ax.text(29, 11, "Neon Serverless / Local Postgres 17\nAlembic Migrations | 14 Relational Models\nRow-Level Scoping by user_id", ha='center', fontsize=7.5, color="#475569")

d2 = patches.FancyBboxPatch((54, 6), 34, 17, boxstyle="round,pad=0.5", ec="#c084fc", fc="#ffffff", lw=1)
ax.add_patch(d2)
ax.text(71, 17, "External AI Engine (Groq Cloud SDK)", ha='center', fontsize=8.5, fontweight='bold')
ax.text(71, 11, "Vision: Qwen 3.8-27B Multimodal\nText: GPT-OSS-120B Inference\nTimeout & Exponential Retries", ha='center', fontsize=7.5, color="#475569")

# Connecting Arrows
ax.annotate("", xy=(50, 66), xytext=(50, 62), arrowprops=dict(arrowstyle="<->", color="#0f172a", lw=1.5))
ax.text(52, 64, "HTTPS / REST JSON (CORS + JWT)", fontsize=7.5, color="#0f172a", fontweight='bold')

ax.annotate("", xy=(29, 34), xytext=(29, 23), arrowprops=dict(arrowstyle="<->", color="#0f172a", lw=1.5))
ax.text(31, 28, "psycopg Connection Pool", fontsize=7.5, color="#0f172a")

ax.annotate("", xy=(71, 34), xytext=(71, 23), arrowprops=dict(arrowstyle="<->", color="#0f172a", lw=1.5))
ax.text(73, 28, "Groq SDK HTTPS API", fontsize=7.5, color="#0f172a")

plt.tight_layout()
plt.savefig("report_assets/fig_4_1_architecture.png", bbox_inches='tight')
plt.close()

# 2. DFD Level 0 (Context Diagram)
fig, ax = plt.subplots(figsize=(8, 4.5), dpi=300)
ax.set_xlim(0, 100)
ax.set_ylim(0, 60)
ax.axis('off')

# User Entity
u_box = patches.FancyBboxPatch((5, 18), 20, 24, boxstyle="round,pad=0.5", ec="#1e293b", fc="#f8fafc", lw=1.5)
ax.add_patch(u_box)
ax.text(15, 33, "PRIMARY USER\n(Household Member)", ha='center', fontsize=8.5, fontweight='bold')
ax.text(15, 23, "Mobile / Desktop\nWeb Browser", ha='center', fontsize=7.5, color="#475569")

# System Process
s_circle = patches.Circle((50, 30), 16, ec="#059669", fc="#ecfdf5", lw=2)
ax.add_patch(s_circle)
ax.text(50, 33, "0.0\nFridgeChef AI", ha='center', fontsize=10, fontweight='bold', color="#047857")
ax.text(50, 25, "Integrated System", ha='center', fontsize=8, color="#065f46")

# Groq Entity
g_box = patches.FancyBboxPatch((75, 18), 20, 24, boxstyle="round,pad=0.5", ec="#6d28d9", fc="#faf5ff", lw=1.5)
ax.add_patch(g_box)
ax.text(85, 33, "GROQ CLOUD\nAI INFERENCE", ha='center', fontsize=8.5, fontweight='bold')
ax.text(85, 23, "Qwen 3.8-27B\nGPT-OSS-120B", ha='center', fontsize=7.5, color="#475569")

# Arrows User <-> System
ax.annotate("", xy=(34, 34), xytext=(25, 34), arrowprops=dict(arrowstyle="->", color="#0284c7", lw=1.2))
ax.text(29, 36, "Images, Inventory Edits,\nPreferences, Plan Requests", ha='center', fontsize=6.5, color="#0369a1")

ax.annotate("", xy=(25, 26), xytext=(34, 26), arrowprops=dict(arrowstyle="->", color="#059669", lw=1.2))
ax.text(29, 21, "Freshness Alerts, Recipes,\nMeal Plans, Shopping Lists", ha='center', fontsize=6.5, color="#047857")

# Arrows System <-> Groq
ax.annotate("", xy=(75, 34), xytext=(66, 34), arrowprops=dict(arrowstyle="->", color="#6d28d9", lw=1.2))
ax.text(70.5, 36, "Processed Image Bytes,\nStructured Prompts", ha='center', fontsize=6.5, color="#6d28d9")

ax.annotate("", xy=(66, 26), xytext=(75, 26), arrowprops=dict(arrowstyle="->", color="#6d28d9", lw=1.2))
ax.text(70.5, 21, "JSON Ingredient Candidates,\nRecipe Generation", ha='center', fontsize=6.5, color="#6d28d9")

plt.tight_layout()
plt.savefig("report_assets/fig_4_2_dfd_l0.png", bbox_inches='tight')
plt.close()

# 3. Deployment Topology Diagram
fig, ax = plt.subplots(figsize=(9, 4.5), dpi=300)
ax.set_xlim(0, 100)
ax.set_ylim(0, 50)
ax.axis('off')

# Client
b1 = patches.FancyBboxPatch((4, 15), 18, 22, boxstyle="round,pad=0.5", ec="#0284c7", fc="#f0f9ff", lw=1.5)
ax.add_patch(b1)
ax.text(13, 29, "Client Browser", ha='center', fontsize=9, fontweight='bold', color="#0369a1")
ax.text(13, 20, "Desktop / Mobile\nMemory Access Token\nSessionStorage Flag", ha='center', fontsize=7.5, color="#475569")

# Netlify
b2 = patches.FancyBboxPatch((28, 15), 20, 22, boxstyle="round,pad=0.5", ec="#0ea5e9", fc="#ffffff", lw=1.2)
ax.add_patch(b2)
ax.text(38, 29, "Netlify Edge CDN", ha='center', fontsize=9, fontweight='bold', color="#0284c7")
ax.text(38, 20, "https://fridgeychefai.\nnetlify.app\nStatic HTML/JS/CSS\nVITE_API_BASE_URL", ha='center', fontsize=7.5, color="#475569")

# Render
b3 = patches.FancyBboxPatch((54, 15), 20, 22, boxstyle="round,pad=0.5", ec="#059669", fc="#ecfdf5", lw=1.2)
ax.add_patch(b3)
ax.text(64, 29, "Render Cloud", ha='center', fontsize=9, fontweight='bold', color="#047857")
ax.text(64, 20, "FastAPI Docker App\nGunicorn + Uvicorn\nCORS_ORIGINS Config\nRate Limiters (In-Proc)", ha='center', fontsize=7.5, color="#475569")

# Neon DB
b4 = patches.FancyBboxPatch((79, 26), 18, 18, boxstyle="round,pad=0.5", ec="#7c3aed", fc="#faf5ff", lw=1.2)
ax.add_patch(b4)
ax.text(88, 37, "Neon.tech Postgres", ha='center', fontsize=8.5, fontweight='bold', color="#6d28d9")
ax.text(88, 30, "Cloud PostgreSQL 16\nSSL Encrypted\n14 Relational Tables", ha='center', fontsize=7, color="#475569")

# Groq Cloud
b5 = patches.FancyBboxPatch((79, 4), 18, 18, boxstyle="round,pad=0.5", ec="#d97706", fc="#fffbeb", lw=1.2)
ax.add_patch(b5)
ax.text(88, 15, "Groq Cloud API", ha='center', fontsize=8.5, fontweight='bold', color="#b45309")
ax.text(88, 8, "LPU AI Inference\nVision & Text Models\n20s Hard Timeout", ha='center', fontsize=7, color="#475569")

# Arrows
ax.annotate("", xy=(28, 26), xytext=(22, 26), arrowprops=dict(arrowstyle="->", color="#0284c7", lw=1.2))
ax.text(25, 28, "Load SPA", ha='center', fontsize=6.5, color="#0284c7")

ax.annotate("", xy=(54, 26), xytext=(22, 18), arrowprops=dict(arrowstyle="->", color="#059669", lw=1.2, connectionstyle="arc3,rad=-0.2"))
ax.text(38, 11, "Cross-Origin REST API Calls (/api/v1)", ha='center', fontsize=7, color="#047857", fontweight='bold')

ax.annotate("", xy=(79, 35), xytext=(74, 30), arrowprops=dict(arrowstyle="<->", color="#7c3aed", lw=1.2))
ax.text(77, 33, "SQL", ha='center', fontsize=7, color="#7c3aed")

ax.annotate("", xy=(79, 13), xytext=(74, 20), arrowprops=dict(arrowstyle="<->", color="#d97706", lw=1.2))
ax.text(77, 16, "Inference", ha='center', fontsize=7, color="#d97706")

plt.tight_layout()
plt.savefig("report_assets/fig_7_1_deployment.png", bbox_inches='tight')
plt.close()

print("Diagrams successfully generated in report_assets/")

# 4. Flowchart for Vision Ingestion & Verification
fig, ax = plt.subplots(figsize=(8, 7), dpi=300)
ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.axis('off')

# Steps
steps = [
    (90, "1. User Captures / Selects Fridge Photo in Web Client (Mobile/Desktop)", "#f0f9ff", "#0284c7"),
    (78, "2. Frontend Sends Multipart Upload to POST /api/v1/scans", "#f0f9ff", "#0284c7"),
    (66, "3. Backend Media Pipeline: Strips EXIF (GPS/Device), Resizes Max 1600px, Validates Format", "#ecfdf5", "#059669"),
    (54, "4. Groq Vision Ingestion (Qwen 3.8-27B): Returns JSON Detected Ingredient Labels & Confidence", "#faf5ff", "#7c3aed"),
    (42, "5. Canonical Normalization: Matches AI Labels to Standard Catalogue IDs (e.g., 'lettuce')", "#ecfdf5", "#059669"),
    (30, "6. Candidate Verification UI: Displays Detected Items, Quantities, and Confidence Tags", "#fffbeb", "#d97706"),
    (18, "7. User Reviews, Adjusts Quantities, Corrects Unrecognized Items, and Clicks Save", "#fffbeb", "#d97706"),
    (6, "8. POST /api/v1/scans/{id}/confirm: Batch Inserts Verified Items to User Inventory with Shelf-Life", "#ecfdf5", "#059669"),
]

for y, text, fc, ec in steps:
    box = patches.FancyBboxPatch((8, y-4), 84, 8, boxstyle="round,pad=0.6", ec=ec, fc=fc, lw=1.2)
    ax.add_patch(box)
    ax.text(50, y, text, ha='center', va='center', fontsize=7.5, fontweight='bold', color="#1e293b")
    if y > 6:
        ax.annotate("", xy=(50, y-4), xytext=(50, y-8), arrowprops=dict(arrowstyle="<-", color="#64748b", lw=1.2))

plt.tight_layout()
plt.savefig("report_assets/fig_6_1_flowchart_scan.png", bbox_inches='tight')
plt.close()

# 5. Flowchart for Recipe Ranking Algorithm
fig, ax = plt.subplots(figsize=(8, 6.5), dpi=300)
ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.axis('off')

steps_recipe = [
    (90, "1. Trigger: User Opens Dashboard or Recommendations View (GET /api/v1/recommendations)", "#f0f9ff", "#0284c7"),
    (77, "2. Query Active Inventory: Retrieve user items (where deleted_at is null) and ShelfLife", "#ecfdf5", "#059669"),
    (64, "3. Fetch Recipe Catalogue & User Preferences (Dietary: Veg/Non-Veg, Cuisine, Allergens)", "#ecfdf5", "#059669"),
    (51, "4. Compute Deterministic Scoring Components:\n- Coverage Score (w=0.35)  |  - Urgency Score (w=0.30)\n- Quantity Fit (w=0.15)       |  - Preference Match (w=0.10)  |  - Time Fit (w=0.10)", "#faf5ff", "#7c3aed"),
    (34, "5. Apply Hard Filters: Discard recipes violating user allergen constraints", "#fee2e2", "#dc2626"),
    (21, "6. Rank Recipes by Total Composite Score (Descending) & Mark Missing Ingredients", "#ecfdf5", "#059669"),
    (8, "7. Cache Results (RecommendationCache) & Return Paginated Top Candidates to Client", "#fffbeb", "#d97706"),
]

for y, text, fc, ec in steps_recipe:
    h = 9 if "\n" in text else 7
    box = patches.FancyBboxPatch((6, y-4), 88, h, boxstyle="round,pad=0.6", ec=ec, fc=fc, lw=1.2)
    ax.add_patch(box)
    ax.text(50, y+(1 if "\n" in text else 0), text, ha='center', va='center', fontsize=7.5, fontweight='bold', color="#1e293b")
    if y > 8:
        ax.annotate("", xy=(50, y-4), xytext=(50, y-9), arrowprops=dict(arrowstyle="<-", color="#64748b", lw=1.2))

plt.tight_layout()
plt.savefig("report_assets/fig_6_2_flowchart_recipe.png", bbox_inches='tight')
plt.close()

print("Flowcharts successfully generated!")

# 6. Entity-Relationship Diagram (ERD)
fig, ax = plt.subplots(figsize=(10, 7.5), dpi=300)
ax.set_xlim(0, 100)
ax.set_ylim(0, 100)
ax.axis('off')

# Core Tables layout
tables = [
    # (x, y, w, h, name, fields, color)
    (4, 72, 26, 24, "User", "PK id (UUID)\nemail (VARCHAR, UQ)\npassword_hash (VARCHAR)\ndisplay_name (VARCHAR)\ncreated_at, deleted_at", "#e0f2fe", "#0284c7"),
    (37, 72, 26, 24, "UserPreference", "PK id (UUID)\nFK user_id (UUID, UQ)\ndietary_type (ENUM)\nhousehold_size (INT)\nallergens, cuisines (JSONB)", "#e0f2fe", "#0284c7"),
    (70, 72, 26, 24, "RefreshToken", "PK id (UUID)\nFK user_id (UUID)\ntoken_hash (VARCHAR)\nexpires_at (TIMESTAMP)\nrevoked_at (TIMESTAMP)", "#e0f2fe", "#0284c7"),

    (4, 38, 26, 26, "InventoryItem", "PK id (UUID)\nFK user_id (UUID)\nFK ingredient_id (UUID)\nquantity (DECIMAL)\nunit (ENUM), storage (ENUM)\npurchase_date, expiry_date", "#ecfdf5", "#059669"),
    (37, 38, 26, 26, "Ingredient (Catalogue)", "PK id (UUID)\ncanonical_id (VARCHAR, UQ)\nname (VARCHAR), category (ENUM)\nalternative_names (JSONB)\ncreated_at (TIMESTAMP)", "#ecfdf5", "#059669"),
    (70, 38, 26, 26, "ShelfLife", "PK id (UUID)\nFK ingredient_id (UUID, UQ)\npantry_days (INT)\nfridge_days (INT)\nfreezer_days (INT)", "#ecfdf5", "#059669"),

    (4, 4, 26, 26, "MealPlan", "PK id (UUID)\nFK user_id (UUID)\nFK recipe_id (UUID)\nplan_date (DATE)\nmeal_type (ENUM: B,L,D)\nservings (INT)", "#faf5ff", "#7c3aed"),
    (37, 4, 26, 26, "Recipe (Catalogue)", "PK id (UUID)\ntitle (VARCHAR), cuisine (VARCHAR)\nprep_time_mins, cook_time_mins\ndietary_flags (JSONB)\ninstructions (JSONB)", "#faf5ff", "#7c3aed"),
    (70, 4, 26, 26, "RecipeIngredient", "PK id (UUID)\nFK recipe_id (UUID)\nFK ingredient_id (UUID)\nquantity (DECIMAL), unit (ENUM)\nis_mandatory (BOOLEAN)", "#faf5ff", "#7c3aed"),
]

for x, y, w, h, name, fields, fc, ec in tables:
    box = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.5", ec=ec, fc=fc, lw=1.2)
    ax.add_patch(box)
    ax.text(x + w/2, y + h - 3, name, ha='center', fontsize=8.5, fontweight='bold', color="#0f172a")
    ax.plot([x, x+w], [y + h - 5.5, y + h - 5.5], color=ec, lw=1)
    ax.text(x + 2, y + h - 8, fields, ha='left', va='top', fontsize=6.8, color="#334155")

# Draw relation lines
# User -> UserPreference (1 to 1)
ax.annotate("", xy=(37, 84), xytext=(30, 84), arrowprops=dict(arrowstyle="->", color="#0284c7", lw=1))
# User -> RefreshToken (1 to N)
ax.annotate("", xy=(70, 84), xytext=(63, 84), arrowprops=dict(arrowstyle="->", color="#0284c7", lw=1))
# User -> InventoryItem (1 to N)
ax.annotate("", xy=(17, 64), xytext=(17, 72), arrowprops=dict(arrowstyle="<-", color="#0f172a", lw=1))
# Ingredient -> ShelfLife (1 to 1)
ax.annotate("", xy=(70, 51), xytext=(63, 51), arrowprops=dict(arrowstyle="->", color="#059669", lw=1))
# Ingredient -> InventoryItem (1 to N)
ax.annotate("", xy=(30, 51), xytext=(37, 51), arrowprops=dict(arrowstyle="<-", color="#059669", lw=1))
# Recipe -> RecipeIngredient (1 to N)
ax.annotate("", xy=(70, 17), xytext=(63, 17), arrowprops=dict(arrowstyle="->", color="#7c3aed", lw=1))
# Ingredient -> RecipeIngredient (1 to N)
ax.annotate("", xy=(83, 38), xytext=(83, 30), arrowprops=dict(arrowstyle="<-", color="#7c3aed", lw=1))
# Recipe -> MealPlan (1 to N)
ax.annotate("", xy=(30, 17), xytext=(37, 17), arrowprops=dict(arrowstyle="<-", color="#7c3aed", lw=1))

plt.tight_layout()
plt.savefig("report_assets/fig_4_5_erd.png", bbox_inches='tight')
plt.close()
print("ERD diagram generated!")

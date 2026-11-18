/**
 * Externalized UI strings dictionary per PRD NFR-053.
 * Supports English at launch with ready keys for Hindi localization.
 */

export const strings = {
  app: {
    title: 'FridgeChef AI',
    tagline: 'Zero Food Waste, Smarter Meals',
  },
  nav: {
    home: 'Home',
    inventory: 'Inventory',
    scan: 'Scan',
    recipes: 'Recipes',
    plan: 'Plan',
    shopping: 'Shopping',
    settings: 'Settings',
  },
  status: {
    use_first: 'Use First',
    use_soon: 'Use Soon',
    safe: 'Fresh & Safe',
  },
  dashboard: {
    scanButton: 'Scan Fridge',
    freshnessOverview: 'Fridge Freshness',
    topRecommendations: 'Tonight\'s Recommendations',
    activePlan: 'Active Meal Plan',
    impactSummary: 'Monthly Impact',
    wastePrevented: 'Waste Prevented',
    moneySaved: 'Money Saved',
  },
  scan: {
    title: 'Scan Your Fridge or Pantry',
    cameraPrompt: 'Take a clear photo of items on your shelves or counter',
    analyzing: 'Looking at your fridge…',
    verifyTitle: 'Verify Detected Items',
    verifySubtitle: 'Review items found, adjust quantities, and confirm before saving.',
    saveToInventory: 'Save to Inventory',
    discard: 'Discard Scan',
  },
  inventory: {
    title: 'Kitchen Inventory',
    addItem: 'Add Item',
    tabs: {
      all: 'All',
      use_first: 'Use First',
      use_soon: 'Use Soon',
      safe: 'Safe',
    },
    useAction: 'Used',
    wasteAction: 'Wasted',
    deleteAction: 'Remove',
    emptyTitle: 'No items in this category',
    emptySubtitle: 'Scan your fridge or add items manually to start tracking freshness.',
  },
  recipes: {
    title: 'Recommended Recipes',
    matchPercent: 'match',
    servings: 'servings',
    cookTime: 'mins',
    usesExpiring: 'Uses expiring ingredients',
    cookedButton: 'Cooked this!',
    ingredientsTitle: 'Ingredients',
    stepsTitle: 'Cooking Steps',
    nutritionTitle: 'Estimated Nutrition',
  },
  plan: {
    title: '7-Day Meal Plan',
    regenerate: 'Regenerate',
    lock: 'Lock',
    unlock: 'Unlock',
    generateNew: 'Generate New 7-Day Plan',
    lowVarietyNotice: 'Low variety mode active based on your pantry and preferences.',
  },
  shopping: {
    title: 'Shopping List',
    empty: 'Your shopping list is clear!',
    markBought: 'Mark Bought',
    addToInventoryPrompt: 'Add bought items to your fridge inventory?',
    totalCost: 'Estimated Total',
  },
  settings: {
    title: 'Settings & Preferences',
    diet: 'Dietary Preference',
    spice: 'Spice Tolerance',
    cuisines: 'Favorite Cuisines',
    household: 'Household Size',
    exportData: 'Export All My Data (JSON)',
    deleteAccount: 'Delete Account',
    logout: 'Log Out',
  },
};


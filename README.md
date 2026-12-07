# 🌳 Riyadh Afforestation Cooling Simulator

**Estimate current surface heat in Riyadh neighborhoods and simulate how afforestation reduces it using  text prompts, Landsat 9 satellite imagery, and Google Earth Engine.**

> 🔒 **Note:** This public repository contains a masked version of the code. API keys, cloud project IDs, and proprietary simulation/calibration logic are hidden here.

---

## 💡 What It Does
High surface temperatures are a major challenge in hot arid cities like Riyadh. This project makes thermal simulation simple and accessible:

1. **Understand Your Prompt:** You type a natural request (such as *"حي السفارات نسبة التشجير 10%"*), and an LLM extracts the neighborhood name and target afforestation percentage.
2. **Fetch Satellite & Location Data:** The app finds the neighborhood coordinates (`Nominatim`) and pulls recent **Landsat 9** data via **Google Earth Engine**.
3. **Show Cooling Impact:** It estimates current Land Surface Temperature (**LST**) and vegetation (**NDVI**), then displays simulated cooling on an interactive map.

---

## 📊 Sample Output — Al-Safarat District
| Input / Metric | Result |
| :--- | :--- |
| **Prompt** | `"حي السفارات نسبة التشجير 10%"` |
| **Current Surface Temp** | `38.3 °C` |
| **Expected Cooling** | `-4.05 °C` |

---

## 🛠️ Built With
`Python` · `Streamlit` · `Google Earth Engine` · `Landsat 9` · `geemap` · `geopy` · `Groq API`

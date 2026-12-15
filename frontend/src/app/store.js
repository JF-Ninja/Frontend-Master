import { configureStore } from "@reduxjs/toolkit";
import analyticsReducer from "../features/analyticsForecast/analyticsSlice.js";
import alertsReducer from "../features/riskAlerts/alertsSlice.js";
import authReducer from "../features/auth/authSlice.js";
import catalogReducer from "../features/nbsCatalog/catalogSlice.js";
import uiReducer from "./uiSlice.js";

export const store = configureStore({
  reducer: {
    auth: authReducer,
    catalog: catalogReducer,
    analytics: analyticsReducer,
    alerts: alertsReducer,
    ui: uiReducer,
  },
});

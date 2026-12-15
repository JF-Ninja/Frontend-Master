import { createAsyncThunk, createSlice } from "@reduxjs/toolkit";
import { httpClient } from "../../shared/api/httpClient.js";

export const fetchAlerts = createAsyncThunk("alerts/fetch", async ({ threshold, scenario }) => {
  return httpClient(`/alerts?threshold=${threshold}&scenario=${scenario}`);
});

export const evaluateAlerts = createAsyncThunk(
  "alerts/evaluate",
  async ({ threshold, scenario }) => {
    return httpClient("/alerts/evaluate", {
      method: "POST",
      body: JSON.stringify({ threshold, scenario }),
    });
  },
);

const alertsSlice = createSlice({
  name: "alerts",
  initialState: {
    threshold: 60,
    items: [],
    counts: { total: 0, critical: 0, watch: 0 },
    status: "idle",
    error: null,
  },
  reducers: {
    setThreshold(state, action) {
      state.threshold = action.payload;
    },
    setLocalAlerts(state, action) {
      state.items = action.payload;
      state.counts = {
        total: action.payload.length,
        critical: action.payload.filter((item) => item.riskLevel === "critical").length,
        watch: action.payload.filter((item) => item.riskLevel === "watch").length,
      };
    },
  },
  extraReducers: (builder) => {
    const pending = (state) => {
      state.status = "loading";
      state.error = null;
    };
    const fulfilled = (state, action) => {
      state.status = "succeeded";
      state.items = action.payload.alerts;
      state.counts = action.payload.counts;
    };
    const rejected = (state, action) => {
      state.status = "failed";
      state.error = action.error.message;
    };
    builder
      .addCase(fetchAlerts.pending, pending)
      .addCase(fetchAlerts.fulfilled, fulfilled)
      .addCase(fetchAlerts.rejected, rejected)
      .addCase(evaluateAlerts.pending, pending)
      .addCase(evaluateAlerts.fulfilled, fulfilled)
      .addCase(evaluateAlerts.rejected, rejected);
  },
});

export const { setThreshold, setLocalAlerts } = alertsSlice.actions;
export default alertsSlice.reducer;

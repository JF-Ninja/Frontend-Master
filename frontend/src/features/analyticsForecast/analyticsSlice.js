import { createAsyncThunk, createSlice } from "@reduxjs/toolkit";
import { httpClient } from "../../shared/api/httpClient.js";

export const fetchAnalytics = createAsyncThunk(
  "analytics/fetch",
  async ({ assetId, scenario }) => {
    return httpClient(`/analytics/${assetId}?scenario=${scenario}`);
  },
);

const analyticsSlice = createSlice({
  name: "analytics",
  initialState: {
    scenario: "baseline",
    data: null,
    status: "idle",
    error: null,
  },
  reducers: {
    setScenario(state, action) {
      state.scenario = action.payload;
    },
  },
  extraReducers: (builder) => {
    builder
      .addCase(fetchAnalytics.pending, (state) => {
        state.status = "loading";
        state.error = null;
      })
      .addCase(fetchAnalytics.fulfilled, (state, action) => {
        state.status = "succeeded";
        state.data = action.payload;
      })
      .addCase(fetchAnalytics.rejected, (state, action) => {
        state.status = "failed";
        state.error = action.error.message;
      });
  },
});

export const { setScenario } = analyticsSlice.actions;
export default analyticsSlice.reducer;

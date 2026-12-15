import { createAsyncThunk, createSlice } from "@reduxjs/toolkit";
import { httpClient } from "../../shared/api/httpClient.js";

export const fetchAssets = createAsyncThunk("catalog/fetchAssets", async () => {
  return httpClient("/assets");
});

const catalogSlice = createSlice({
  name: "catalog",
  initialState: {
    assets: [],
    selectedAssetId: null,
    status: "idle",
    error: null,
  },
  reducers: {
    selectAsset(state, action) {
      state.selectedAssetId = action.payload;
    },
  },
  extraReducers: (builder) => {
    builder
      .addCase(fetchAssets.pending, (state) => {
        state.status = "loading";
        state.error = null;
      })
      .addCase(fetchAssets.fulfilled, (state, action) => {
        state.status = "succeeded";
        state.assets = action.payload;
        if (!state.selectedAssetId && action.payload.length > 0) {
          state.selectedAssetId = action.payload[0].id;
        }
      })
      .addCase(fetchAssets.rejected, (state, action) => {
        state.status = "failed";
        state.error = action.error.message;
      });
  },
});

export const { selectAsset } = catalogSlice.actions;
export default catalogSlice.reducer;

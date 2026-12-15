import { createSlice } from "@reduxjs/toolkit";

const uiSlice = createSlice({
  name: "ui",
  initialState: {
    sidebarCollapsed: false,
    drawerOpen: false,
    mapBase: "map",
  },
  reducers: {
    toggleSidebar(state) {
      state.sidebarCollapsed = !state.sidebarCollapsed;
    },
    setDrawerOpen(state, action) {
      state.drawerOpen = action.payload;
    },
    setMapBase(state, action) {
      state.mapBase = action.payload;
    },
  },
});

export const { toggleSidebar, setDrawerOpen, setMapBase } = uiSlice.actions;
export default uiSlice.reducer;

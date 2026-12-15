import { createAsyncThunk, createSlice } from "@reduxjs/toolkit";
import { getStoredUser, getToken, httpClient, setStoredUser, setToken } from "../../shared/api/httpClient.js";

function storeSession(data) {
  setToken(data.accessToken);
  setStoredUser(data.user);
}

export const registerUser = createAsyncThunk("auth/register", async ({ name, email, password, city }) => {
  const data = await httpClient("/v1/auth/register", {
    method: "POST",
    body: JSON.stringify({ name, email, password, city }),
  });
  storeSession(data);
  return data;
});

export const loginUser = createAsyncThunk("auth/login", async ({ email, password }) => {
  const data = await httpClient("/v1/auth/login", {
    method: "POST",
    body: JSON.stringify({ email, password }),
  });
  storeSession(data);
  return data;
});

export const fetchCurrentUser = createAsyncThunk("auth/me", async () => {
  try {
    const user = await httpClient("/v1/auth/me");
    setStoredUser(user);
    return user;
  } catch (error) {
    setToken(null);
    setStoredUser(null);
    throw error;
  }
});

export const logoutUser = createAsyncThunk("auth/logout", async () => {
  try {
    await httpClient("/v1/auth/logout", { method: "POST" });
  } finally {
    setToken(null);
    setStoredUser(null);
  }
});

const authSlice = createSlice({
  name: "auth",
  initialState: {
    user: getStoredUser(),
    token: getToken(),
    status: "idle",
    error: null,
  },
  reducers: {},
  extraReducers: (builder) => {
    builder
      .addCase(loginUser.pending, (state) => {
        state.status = "loading";
        state.error = null;
      })
      .addCase(loginUser.fulfilled, (state, action) => {
        state.status = "succeeded";
        state.user = action.payload.user;
        state.token = action.payload.accessToken;
      })
      .addCase(registerUser.pending, (state) => {
        state.status = "loading";
        state.error = null;
      })
      .addCase(registerUser.fulfilled, (state, action) => {
        state.status = "succeeded";
        state.user = action.payload.user;
        state.token = action.payload.accessToken;
      })
      .addCase(registerUser.rejected, (state, action) => {
        state.status = "failed";
        state.error = action.error.message;
      })
      .addCase(loginUser.rejected, (state, action) => {
        state.status = "failed";
        state.error = action.error.message;
      })
      .addCase(fetchCurrentUser.pending, (state) => {
        state.status = "loading";
      })
      .addCase(fetchCurrentUser.fulfilled, (state, action) => {
        state.status = "succeeded";
        state.user = action.payload;
        setStoredUser(action.payload);
      })
      .addCase(fetchCurrentUser.rejected, (state, action) => {
        state.status = "failed";
        state.user = null;
        state.token = null;
        setStoredUser(null);
        state.error = action.error.message;
      })
      .addCase(logoutUser.fulfilled, (state) => {
        state.user = null;
        state.token = null;
        setStoredUser(null);
        state.status = "idle";
        state.error = null;
      });
  },
});

export default authSlice.reducer;

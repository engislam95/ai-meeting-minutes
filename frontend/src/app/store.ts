import { configureStore } from "@reduxjs/toolkit";
import { meetingsApi } from "../features/meetings/api/meetingsApi";

export const store = configureStore({
  reducer: {
    [meetingsApi.reducerPath]: meetingsApi.reducer,
  },

  middleware: (getDefaultMiddleware) =>
    getDefaultMiddleware().concat(meetingsApi.middleware),
});

export type RootState = ReturnType<typeof store.getState>;
export type AppDispatch = typeof store.dispatch;

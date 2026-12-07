import { createApi, fetchBaseQuery } from "@reduxjs/toolkit/query/react";

import type {
  MeetingUploadResponse,
  MeetingStatusResponse,
  MeetingTranscriptResponse,
  MeetingMinutesResponse,
} from "../types/meeting.types";

export const meetingsApi = createApi({
  reducerPath: "meetingsApi",

  baseQuery: fetchBaseQuery({
    baseUrl: `${import.meta.env.VITE_API_BASE_URL}/meetings`,
  }),

  tagTypes: ["Meeting"],

  endpoints: (builder) => ({
    uploadMeeting: builder.mutation<MeetingUploadResponse, File>({
      query: (file) => {
        const formData = new FormData();
        formData.append("file", file);

        return {
          url: "/",
          method: "POST",
          body: formData,
        };
      },
    }),

    getMeetingStatus: builder.query<MeetingStatusResponse, string>({
      query: (meetingId) => `/${meetingId}/status`,
      providesTags: (_result, _error, meetingId) => [
        { type: "Meeting", id: meetingId },
      ],
    }),
    getMeetingTranscript: builder.query<MeetingTranscriptResponse, string>({
      query: (meetingId) => `/${meetingId}/transcript`,
      providesTags: (_result, _error, meetingId) => [
        { type: "Meeting", id: meetingId },
      ],
    }),

    updateMeetingTranscript: builder.mutation<
      MeetingTranscriptResponse,
      { meetingId: string; text: string; segments: unknown[] }
    >({
      query: ({ meetingId, text, segments }) => ({
        url: `/${meetingId}/transcript`,
        method: "PUT",
        body: { text, segments },
      }),
      invalidatesTags: (_result, _error, { meetingId }) => [
        { type: "Meeting", id: meetingId },
      ],
    }),

    generateMeetingMinutes: builder.mutation<MeetingMinutesResponse, string>({
      query: (meetingId) => ({
        url: `/${meetingId}/minutes`,
        method: "POST",
      }),
      invalidatesTags: (_result, _error, meetingId) => [
        { type: "Meeting", id: meetingId },
      ],
    }),

    getMeetingMinutes: builder.query<MeetingMinutesResponse, string>({
      query: (meetingId) => `/${meetingId}/minutes`,
      providesTags: (_result, _error, meetingId) => [
        { type: "Meeting", id: meetingId },
      ],
    }),

    exportMeetingMinutes: builder.query<Blob, string>({
      query: (meetingId) => ({
        url: `/${meetingId}/minutes/export`,
        params: {
          format: "markdown",
        },
        responseHandler: (response) => response.blob(),
      }),
    }),
  }),
});

export const {
  useUploadMeetingMutation,
  useGetMeetingStatusQuery,
  useGetMeetingTranscriptQuery,
  useUpdateMeetingTranscriptMutation,
  useGenerateMeetingMinutesMutation,
  useGetMeetingMinutesQuery,
  useLazyExportMeetingMinutesQuery,
} = meetingsApi;

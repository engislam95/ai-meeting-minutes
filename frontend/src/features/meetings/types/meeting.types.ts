export interface MeetingUploadResponse {
  id: string;
  status: string;
}

export type MeetingStatus =
  | "uploaded"
  | "transcribing"
  | "transcribed"
  | "failed";

export interface MeetingStatusResponse {
  id: string;
  filename: string;
  status: MeetingStatus;
  created_at: string;
}

export interface MeetingTranscriptResponse {
  id: string;
  status: MeetingStatus;
  transcript: {
    text: string;
    segments: unknown[];
  };
}

export interface MeetingMinutesResponse {
  title: string;
  summary: string;
  attendees: unknown;
  discussion_points: unknown[];
  decisions: unknown[];
  action_items: unknown[];
}

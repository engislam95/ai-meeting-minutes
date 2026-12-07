import { useParams } from "react-router";
import { useState } from "react";

import { useGetMeetingStatusQuery } from "../api/meetingsApi";

import MeetingStatusCard from "../components/details/MeetingStatusCard";
import TranscriptSection from "../components/details/TranscriptSection";
import MeetingMinutesSection from "../components/details/MeetingMinutesSection";

type MeetingTab = "transcript" | "minutes";

export default function MeetingDetailsPage() {
  const { meetingId } = useParams<{ meetingId: string }>();

  const [activeTab, setActiveTab] = useState<MeetingTab>("transcript");

  const {
    data: meeting,
    isLoading,
    isError,
  } = useGetMeetingStatusQuery(meetingId ?? "", {
    skip: !meetingId,
    pollingInterval: 2000,
    skipPollingIfUnfocused: true,
  });

  if (isLoading) {
    return <p className="text-slate-500">Loading meeting...</p>;
  }

  if (isError || !meeting) {
    return (
      <div className="rounded-xl bg-red-50 p-5 text-red-700">
        Failed to load meeting details.
      </div>
    );
  }

  return (
    <div className="mx-auto max-w-5xl space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-slate-900">Meeting Details</h1>
        <p className="mt-1 text-sm text-slate-500">
          Manage your recording, transcript, and AI-generated minutes.
        </p>
      </div>

      <MeetingStatusCard meeting={meeting} />

      {meeting.status === "transcribed" && (
        <div className="space-y-5">
          <div
            role="tablist"
            aria-label="Meeting content"
            className="flex gap-2 border-b border-slate-200"
          >
            <button
              type="button"
              role="tab"
              aria-selected={activeTab === "transcript"}
              onClick={() => setActiveTab("transcript")}
              className={`border-b-2 px-5 py-3 text-sm font-medium transition ${
                activeTab === "transcript"
                  ? "border-blue-600 text-blue-600"
                  : "border-transparent text-slate-500 hover:text-slate-900"
              }`}
            >
              Transcript
            </button>

            <button
              type="button"
              role="tab"
              aria-selected={activeTab === "minutes"}
              onClick={() => setActiveTab("minutes")}
              className={`border-b-2 px-5 py-3 text-sm font-medium transition ${
                activeTab === "minutes"
                  ? "border-blue-600 text-blue-600"
                  : "border-transparent text-slate-500 hover:text-slate-900"
              }`}
            >
              Meeting Minutes
            </button>
          </div>

          <div role="tabpanel">
            {activeTab === "transcript" ? (
              <TranscriptSection meetingId={meeting.id} />
            ) : (
              <MeetingMinutesSection meetingId={meeting.id} />
            )}
          </div>
        </div>
      )}
    </div>
  );
}

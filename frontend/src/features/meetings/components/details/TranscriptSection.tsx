import { useState } from "react";

import {
  useGetMeetingTranscriptQuery,
  useUpdateMeetingTranscriptMutation,
} from "../../api/meetingsApi";

interface TranscriptSectionProps {
  meetingId: string;
}

export default function TranscriptSection({
  meetingId,
}: TranscriptSectionProps) {
  const {
    data: transcriptData,
    isLoading,
    isError,
  } = useGetMeetingTranscriptQuery(meetingId, {
    pollingInterval: 2000,
    skipPollingIfUnfocused: true,
    refetchOnMountOrArgChange: true,
  });

  const [updateMeetingTranscript, { isLoading: isSaving }] =
    useUpdateMeetingTranscriptMutation();

  const [isEditing, setIsEditing] = useState(false);
  const [editedTranscript, setEditedTranscript] = useState("");

  const handleEdit = () => {
    setEditedTranscript(transcriptData?.transcript.text ?? "");
    setIsEditing(true);
  };

  const handleCancel = () => {
    setEditedTranscript(transcriptData?.transcript.text ?? "");
    setIsEditing(false);
  };

  const handleSave = async () => {
    if (!transcriptData) return;

    try {
      await updateMeetingTranscript({
        meetingId,
        text: editedTranscript,
        segments: transcriptData.transcript.segments,
      }).unwrap();

      setIsEditing(false);
    } catch (error) {
      console.error("Failed to update transcript:", error);
    }
  };

  return (
    <section className="rounded-2xl border border-slate-200 bg-white p-6">
      <div className="mb-4 flex items-center justify-between gap-4">
        <div>
          <h2 className="text-lg font-semibold text-slate-900">Transcript</h2>
          <p className="mt-1 text-sm text-slate-500">
            Review and edit your meeting transcript.
          </p>
        </div>

        {!isEditing && transcriptData && (
          <button
            onClick={handleEdit}
            className="rounded-lg border border-slate-200 px-4 py-2 text-sm font-medium text-slate-700 transition hover:bg-slate-50"
          >
            Edit
          </button>
        )}
      </div>

      {isLoading ? (
        <p className="text-sm text-slate-500">Loading transcript...</p>
      ) : isError ? (
        <p className="text-sm text-red-600">Failed to load transcript.</p>
      ) : isEditing ? (
        <>
          <textarea
            value={editedTranscript}
            onChange={(event) => setEditedTranscript(event.target.value)}
            rows={10}
            className="w-full resize-y rounded-xl border border-slate-200 bg-white p-4 text-sm leading-7 text-slate-700 outline-none transition focus:border-blue-500 focus:ring-2 focus:ring-blue-100"
            placeholder="Edit your transcript..."
          />

          <div className="mt-4 flex justify-end gap-3">
            <button
              onClick={handleCancel}
              disabled={isSaving}
              className="rounded-lg border border-slate-200 px-4 py-2 text-sm font-medium text-slate-700 transition hover:bg-slate-50 disabled:opacity-50"
            >
              Cancel
            </button>

            <button
              onClick={handleSave}
              disabled={isSaving || !editedTranscript.trim()}
              className="rounded-lg bg-blue-600 px-4 py-2 text-sm font-medium text-white transition hover:bg-blue-700 disabled:cursor-not-allowed disabled:opacity-50"
            >
              {isSaving ? "Saving..." : "Save changes"}
            </button>
          </div>
        </>
      ) : (
        <div className="whitespace-pre-wrap rounded-xl bg-slate-50 p-4 text-sm leading-7 text-slate-700">
          {transcriptData?.transcript.text || "No transcript available."}
        </div>
      )}
    </section>
  );
}

import {
  useGenerateMeetingMinutesMutation,
  useGetMeetingMinutesQuery,
  useLazyExportMeetingMinutesQuery,
} from "../../api/meetingsApi";

import { Download } from "lucide-react";

interface MeetingMinutesSectionProps {
  meetingId: string;
}

function formatContent(value: unknown): string {
  if (typeof value === "string") return value;

  if (value === null || value === undefined) {
    return "Not available";
  }

  if (typeof value === "number" || typeof value === "boolean") {
    return String(value);
  }

  return JSON.stringify(value, null, 2);
}

interface MinutesListProps {
  title: string;
  items: unknown[];
}

function MinutesList({ title, items }: MinutesListProps) {
  return (
    <div>
      <h3 className="mb-3 font-semibold text-slate-800">{title}</h3>

      {items.length === 0 ? (
        <p className="text-sm text-slate-400">No items available.</p>
      ) : (
        <ul className="space-y-2">
          {items.map((item, index) => (
            <li
              key={index}
              className="whitespace-pre-wrap rounded-lg bg-slate-50 p-3 text-sm leading-6 text-slate-700"
            >
              {formatContent(item)}
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}

export default function MeetingMinutesSection({
  meetingId,
}: MeetingMinutesSectionProps) {
  const [generateMeetingMinutes, { isLoading: isGenerating }] =
    useGenerateMeetingMinutesMutation();

  const {
    data: minutesData,
    isLoading: isMinutesLoading,
    isError: isMinutesError,
    isFetching: isMinutesFetching,
  } = useGetMeetingMinutesQuery(meetingId);

  const handleGenerateMinutes = async () => {
    try {
      await generateMeetingMinutes(meetingId).unwrap();
    } catch (error) {
      console.error("Failed to generate meeting minutes:", error);
    }
  };

  const attendees = minutesData?.attendees;

  const [exportMeetingMinutes, { isFetching: isExporting }] =
    useLazyExportMeetingMinutesQuery();

  const handleExportMinutes = async () => {
    try {
      const blob = await exportMeetingMinutes(meetingId).unwrap();

      const url = window.URL.createObjectURL(blob);
      const link = document.createElement("a");

      link.href = url;
      link.download = `meeting-${meetingId}.md`;

      document.body.appendChild(link);
      link.click();
      link.remove();

      window.URL.revokeObjectURL(url);
    } catch (error) {
      console.error("Failed to export meeting minutes:", error);
    }
  };

  return (
    <section className="rounded-2xl border border-slate-200 bg-white p-6">
      {/* Header */}
      <div className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
        <div>
          <h2 className="text-lg font-semibold text-slate-900">
            Meeting Minutes
          </h2>
          <p className="mt-1 text-sm text-slate-500">
            AI-generated meeting summary and key outcomes.
          </p>
        </div>

        <div className="flex flex-wrap gap-2">
          <button
            onClick={handleGenerateMinutes}
            disabled={isGenerating || isMinutesLoading || isMinutesFetching}
            className="rounded-lg bg-blue-600 px-4 py-2 text-sm font-medium text-white transition hover:bg-blue-700 disabled:cursor-not-allowed disabled:opacity-50"
          >
            {isGenerating
              ? "Generating..."
              : minutesData
                ? "Regenerate Minutes"
                : "Generate Minutes"}
          </button>

          {minutesData && (
            <button
              onClick={handleExportMinutes}
              disabled={isExporting}
              className="inline-flex items-center gap-2 rounded-lg border border-slate-200 px-4 py-2 text-sm font-medium text-slate-700 transition hover:bg-slate-50 disabled:opacity-50"
            >
              <Download size={16} />
              {isExporting ? "Exporting..." : "Export Markdown"}
            </button>
          )}
        </div>
      </div>

      {/* Loading */}
      {isGenerating && (
        <p className="mt-5 text-sm text-blue-600">
          AI is generating your meeting minutes...
        </p>
      )}

      {isMinutesLoading && (
        <p className="mt-5 text-sm text-slate-500">
          Loading meeting minutes...
        </p>
      )}

      {/* Error */}
      {isMinutesError && !minutesData && (
        <p className="mt-5 text-sm text-slate-500">
          No meeting minutes found yet. You can generate them below.
        </p>
      )}

      {/* Minutes content */}
      {minutesData && !isMinutesLoading && (
        <div className="mt-6 space-y-6 border-t border-slate-100 pt-6">
          {/* Title */}
          <div>
            <h3 className="text-xl font-bold text-slate-900">
              {minutesData.title || "Meeting Minutes"}
            </h3>
          </div>

          {/* Summary */}
          <div>
            <h3 className="mb-2 font-semibold text-slate-800">Summary</h3>

            <p className="whitespace-pre-wrap rounded-lg bg-slate-50 p-4 text-sm leading-7 text-slate-700">
              {minutesData.summary || "No summary available yet."}
            </p>
          </div>

          {/* Attendees */}
          <div>
            <h3 className="mb-2 font-semibold text-slate-800">Attendees</h3>

            {attendees === null || attendees === undefined ? (
              <p className="text-sm text-slate-400">No attendees available.</p>
            ) : Array.isArray(attendees) ? (
              attendees.length > 0 ? (
                <ul className="list-inside list-disc space-y-1 text-sm text-slate-700">
                  {attendees.map((attendee, index) => (
                    <li key={index}>{formatContent(attendee)}</li>
                  ))}
                </ul>
              ) : (
                <p className="text-sm text-slate-400">
                  No attendees available.
                </p>
              )
            ) : (
              <p className="whitespace-pre-wrap text-sm text-slate-700">
                {formatContent(attendees)}
              </p>
            )}
          </div>

          {/* Discussion points */}
          <MinutesList
            title="Discussion Points"
            items={minutesData.discussion_points ?? []}
          />

          {/* Decisions */}
          <MinutesList title="Decisions" items={minutesData.decisions ?? []} />

          {/* Action items */}
          <MinutesList
            title="Action Items"
            items={minutesData.action_items ?? []}
          />
        </div>
      )}
    </section>
  );
}

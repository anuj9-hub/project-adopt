let
    Source = Csv.Document(File.Contents(ProjectRoot & "\data\aggregates\mart_segments.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"cohort_week", type date}, {"platform", type text}, {"channel", type text}, {"segment", type text}, {"users", Int64.Type}, {"eligible_d7", Int64.Type}, {"retained_d7", type number}, {"failures", Int64.Type}, {"retries", Int64.Type}, {"first_session_wins", type number}, {"observed_sessions", Int64.Type}}, "en-US")
in
    Typed

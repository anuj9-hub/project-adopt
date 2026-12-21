let
    Source = Csv.Document(File.Contents(ProjectRoot & "\data\aggregates\mart_funnel.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"cohort_week", type date}, {"platform", type text}, {"channel", type text}, {"hours", Int64.Type}, {"opened", Int64.Type}, {"started", Int64.Type}, {"won", Int64.Type}, {"repeated", Int64.Type}, {"median_minutes_to_win", type number}}, "en-US")
in
    Typed

let
    Source = Csv.Document(File.Contents(ProjectRoot & "\data\aggregates\mart_paths.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"cohort_week", type date}, {"platform", type text}, {"step", Int64.Type}, {"action", type text}, {"next_action", type text}, {"users", Int64.Type}}, "en-US")
in
    Typed

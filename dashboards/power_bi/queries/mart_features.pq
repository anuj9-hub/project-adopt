let
    Source = Csv.Document(File.Contents(ProjectRoot & "\data\aggregates\mart_features.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"cohort_week", type date}, {"platform", type text}, {"eligible", Int64.Type}, {"tried_quickplay", Int64.Type}, {"repeated_quickplay", Int64.Type}, {"used_extra_steps", Int64.Type}, {"saw_exception", Int64.Type}}, "en-US")
in
    Typed

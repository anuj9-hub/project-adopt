let
    Source = Csv.Document(File.Contents(ProjectRoot & "\data\aggregates\mart_friction.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"cohort_week", type date}, {"platform", type text}, {"level", Int64.Type}, {"starters", Int64.Type}, {"no_win", Int64.Type}, {"repeated_failures", Int64.Type}}, "en-US")
in
    Typed

let
    Source = Csv.Document(File.Contents(ProjectRoot & "\data\aggregates\mart_weekly.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"week", type date}, {"playing_users", Int64.Type}, {"winners", Int64.Type}, {"completions", Int64.Type}}, "en-US")
in
    Typed

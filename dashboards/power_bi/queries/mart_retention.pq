let
    Source = Csv.Document(File.Contents(ProjectRoot & "\data\aggregates\mart_retention.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"cohort_week", type date}, {"platform", type text}, {"channel", type text}, {"day_n", Int64.Type}, {"eligible", Int64.Type}, {"returned", Int64.Type}, {"rolling_returned", Int64.Type}}, "en-US")
in
    Typed

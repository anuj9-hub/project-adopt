let
    Source = Csv.Document(File.Contents(ProjectRoot & "\data\aggregates\mart_release.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"cohort_week", type date}, {"platform", type text}, {"app_version", type text}, {"device_category", type text}, {"users", Int64.Type}, {"won", Int64.Type}, {"exception_users", Int64.Type}, {"eligible_d7", Int64.Type}, {"returned_d7", type number}}, "en-US")
in
    Typed

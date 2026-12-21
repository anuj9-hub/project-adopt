let
    Source = Csv.Document(File.Contents(ProjectRoot & "\docs\backlog.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"id", type text}, {"finding", type text}, {"proposal", type text}, {"eligible_historical_reach", Int64.Type}, {"impact_to_test", type text}, {"effort_assumption", type text}, {"priority", type text}, {"owner", type text}, {"dependency", type text}, {"acceptance", type text}, {"validation", type text}}, "en-US")
in
    Typed

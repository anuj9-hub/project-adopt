let
    Source = Csv.Document(File.Contents(ProjectRoot & "\data\aggregates\statistics.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"scope", type text}, {"exposure", type text}, {"exposed", Int64.Type}, {"exposed_returned", Int64.Type}, {"reference", Int64.Type}, {"reference_returned", Int64.Type}, {"rate_exposed", type number}, {"rate_reference", type number}, {"difference", type number}, {"relative_risk", type number}, {"low95", type number}, {"high95", type number}, {"p", type number}, {"p_holm", type number}}, "en-US")
in
    Typed

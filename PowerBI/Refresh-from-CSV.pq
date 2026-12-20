let
    Raw = File.Contents(SourcePath),
    Rows = Csv.Document(Raw, [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Rows, [PromoteAllScalars=true]),
    Typed = Table.TransformColumnTypes(Headers, {{"month", type text}, {"product", type text}, {"region", type text}, {"loans", Int64.Type}, {"drawn", Int64.Type}, {"late", Int64.Type}, {"severe", Int64.Type}, {"entered", Int64.Type}, {"exited", Int64.Type}, {"overdue", Int64.Type}, {"unknowns", Int64.Type}}, "en-NZ")
in
    Typed
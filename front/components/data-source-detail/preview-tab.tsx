import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import { useQuery } from '@tanstack/react-query';
import { Database, Table, Eye, Clock, Hash } from 'lucide-react';

interface TableSchema {
  name: string;
  columns: Array<{
    name: string;
    type: string;
    nullable: boolean;
    description?: string;
  }>;
  row_count: number;
  last_updated: string;
}

interface PreviewData {
  columns: string[];
  data: Record<string, unknown>[];
  total_rows: number;
}

interface PreviewTabProps {
  dataSourceId: string;
  projectId: string;
}

export function PreviewTab({ dataSourceId, projectId }: PreviewTabProps) {
  const { data: tableSchemas, isLoading: schemasLoading } = useQuery({
    queryKey: ['data-source-schema', projectId, dataSourceId],
    queryFn: async () => {
      const response = await fetch(`/api/v1/projects/${projectId}/data-sources/${dataSourceId}/schema`);
      if (!response.ok) {
        throw new Error('Failed to fetch table schemas');
      }
      return response.json() as Promise<TableSchema[]>;
    },
  });

  const { data: previewData, isLoading: previewLoading } = useQuery({
    queryKey: ['data-source-preview', projectId, dataSourceId],
    queryFn: async () => {
      const response = await fetch(`/api/v1/projects/${projectId}/data-sources/${dataSourceId}/preview`);
      if (!response.ok) {
        throw new Error('Failed to fetch preview data');
      }
      return response.json() as Promise<PreviewData>;
    },
  });

  const getTypeColor = (type: string) => {
    return 'bg-muted text-foreground';
  };

  const formatDate = (dateString: string) => {
    const date = new Date(dateString);
    return date.toLocaleDateString('en-US', {
      year: 'numeric',
      month: '2-digit',
      day: '2-digit',
      hour: '2-digit',
      minute: '2-digit'
    });
  };

  if (schemasLoading || previewLoading) {
    return (
      <div className="space-y-6">
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {[1, 2, 3].map((i) => (
            <Card key={i} className="animate-pulse">
              <CardHeader>
                <div className="h-4 bg-muted rounded w-1/3"></div>
                <div className="h-3 bg-muted rounded w-1/2 mt-2"></div>
              </CardHeader>
              <CardContent>
                <div className="space-y-2">
                  {[1, 2, 3, 4].map((j) => (
                    <div key={j} className="h-3 bg-muted rounded"></div>
                  ))}
                </div>
              </CardContent>
            </Card>
          ))}
        </div>
        <Card className="animate-pulse">
          <CardContent className="p-6">
            <div className="h-64 bg-muted rounded"></div>
          </CardContent>
        </Card>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      {/* Data Tables Overview */}
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center">
            <Database className="w-5 h-5 mr-2" />
            Data Tables Overview
          </CardTitle>
          <CardDescription>
            Total {tableSchemas?.length || 0} tables with {(tableSchemas?.reduce((sum, table) => sum + table.row_count, 0) || 0).toLocaleString()} records
          </CardDescription>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 lg:grid-cols-2 xl:grid-cols-3 gap-4">
            {tableSchemas?.map((table) => (
              <Card key={table.name} className="border">
                <CardHeader className="pb-3">
                  <CardTitle className="text-base flex items-center">
                    <Table className="w-4 h-4 mr-2 text-primary" />
                    {table.name}
                  </CardTitle>
                  <CardDescription>
                    <div className="flex items-center text-sm">
                      <Hash className="w-3 h-3 mr-1" />
                      {table.row_count.toLocaleString()} records
                    </div>
                  </CardDescription>
                </CardHeader>
                <CardContent className="space-y-2">
                  <div className="text-sm text-muted-foreground">
                    Field Count: {table.columns.length}
                  </div>
                  <div className="text-sm text-muted-foreground">
                    Last Updated: {formatDate(table.last_updated)}
                  </div>
                </CardContent>
              </Card>
            ))}
          </div>
        </CardContent>
      </Card>

      <Tabs defaultValue="schema" className="w-full">
        <TabsList className="grid w-full grid-cols-2">
          <TabsTrigger value="schema">Table Schema</TabsTrigger>
          <TabsTrigger value="preview">Data Preview</TabsTrigger>
        </TabsList>
        
        <TabsContent value="schema" className="space-y-4">
          {tableSchemas?.map((table) => (
            <Card key={table.name}>
              <CardHeader>
                <CardTitle className="text-lg">{table.name}</CardTitle>
                <CardDescription>{table.row_count.toLocaleString()} records</CardDescription>
              </CardHeader>
              <CardContent>
                <div className="overflow-x-auto">
                  <table className="w-full text-sm">
                    <thead>
                      <tr className="border-b">
                        <th className="text-left py-2 font-medium">Field Name</th>
                        <th className="text-left py-2 font-medium">Data Type</th>
                        <th className="text-left py-2 font-medium">Nullable</th>
                        <th className="text-left py-2 font-medium">Description</th>
                      </tr>
                    </thead>
                    <tbody>
                      {table.columns.map((column, index) => (
                        <tr key={index} className="border-b">
                          <td className="py-2 font-medium">{column.name}</td>
                          <td className="py-2">
                            <Badge className={getTypeColor(column.type)}>
                              {column.type}
                            </Badge>
                          </td>
                          <td className="py-2">
                            {column.nullable ? (
                              <Badge variant="outline">Nullable</Badge>
                            ) : (
                              <Badge variant="outline">Required</Badge>
                            )}
                          </td>
                          <td className="py-2 text-muted-foreground">{column.description || '-'}</td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </CardContent>
            </Card>
          ))}
        </TabsContent>

        <TabsContent value="preview" className="space-y-4">
          <Card>
            <CardHeader>
              <CardTitle className="flex items-center">
                <Eye className="w-5 h-5 mr-2" />
                Data Preview
              </CardTitle>
              <CardDescription>
                Showing first 5 records, total {previewData?.total_rows || 0} records
              </CardDescription>
            </CardHeader>
            <CardContent>
              <div className="overflow-x-auto">
                <table className="w-full text-sm">
                  <thead>
                    <tr className="border-b">
                      {previewData?.columns.map((column) => (
                        <th key={column} className="text-left py-2 font-medium">{column}</th>
                      ))}
                    </tr>
                  </thead>
                  <tbody>
                    {previewData?.data.map((row, index) => (
                      <tr key={index} className="border-b">
                        {previewData.columns.map((column) => (
                          <td key={column} className="py-2">
                            {String(row[column] || '-')}
                          </td>
                        ))}
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </CardContent>
          </Card>

          <Card>
            <CardHeader>
              <CardTitle className="text-lg">Data Statistics</CardTitle>
              <CardDescription>Basic statistical information of the data tables</CardDescription>
            </CardHeader>
            <CardContent>
              <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                <div className="text-center">
                  <div className="text-2xl font-bold">{previewData?.columns.length || 0}</div>
                  <div className="text-sm text-muted-foreground">Column Count</div>
                </div>
                <div className="text-center">
                  <div className="text-2xl font-bold">{previewData?.total_rows || 0}</div>
                  <div className="text-sm text-muted-foreground">Total Records</div>
                </div>
                <div className="text-center">
                  <div className="text-2xl font-bold">1</div>
                  <div className="text-sm text-muted-foreground">Preview Tables</div>
                </div>
              </div>
            </CardContent>
          </Card>
        </TabsContent>
      </Tabs>
    </div>
  );
}
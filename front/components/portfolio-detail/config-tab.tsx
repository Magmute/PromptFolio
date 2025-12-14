import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { Button } from '@/components/ui/button';
import { AlertCircle, Plus, Trash2 } from 'lucide-react';
import { Alert, AlertDescription } from '@/components/ui/alert';
import { useState } from 'react';
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '@/components/ui/table';
import { Dialog, DialogContent, DialogHeader, DialogTitle, DialogTrigger } from '@/components/ui/dialog';

interface RealizedGain {
  ticker: string;
  long: number;
  short: number;
}

interface PortfolioPosition {
  ticker: string;
  long: number;
  short: number;
  long_cost_basis: number;
  short_cost_basis: number;
  short_margin_used: number;
}

interface Portfolio {
  id: string;
  name: string;
  description?: string;
  cash: number;
  margin_requirement: number;
  margin_used: number;
  positions: PortfolioPosition[];
  realized_gains: RealizedGain[];
  status?: string;
  created_at?: string;
  updated_at?: string;
  project_id?: string;
}

interface ConfigTabProps {
  portfolio: Portfolio;
  projectId: string;
}

export function ConfigTab({ portfolio, projectId }: ConfigTabProps) {
  const [name, setName] = useState<string>(portfolio.name || '');
  const [description, setDescription] = useState<string>(portfolio.description || '');
  const [cash, setCash] = useState<number>(portfolio.cash || 0);
  const [marginRequirement, setMarginRequirement] = useState<number>(portfolio.margin_requirement || 0.5);
  const [marginUsed, setMarginUsed] = useState<number>(portfolio.margin_used || 0);
  const [positions, setPositions] = useState<PortfolioPosition[]>(portfolio.positions || []);
  const [realizedGains, setRealizedGains] = useState<RealizedGain[]>(portfolio.realized_gains || []);
  const [isEditing, setIsEditing] = useState(false);
  const [showAddPosition, setShowAddPosition] = useState(false);
  const [showAddGain, setShowAddGain] = useState(false);
  const [newPosition, setNewPosition] = useState<PortfolioPosition>({
    ticker: '',
    long: 0,
    short: 0,
    long_cost_basis: 0,
    short_cost_basis: 0,
    short_margin_used: 0
  });
  const [newGain, setNewGain] = useState<RealizedGain>({
    ticker: '',
    long: 0,
    short: 0
  });

  const handleSave = async () => {
    try {
      const response = await fetch(`/api/v1/projects/${projectId}/portfolios/${portfolio.id}`, {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          name,
          description,
          cash,
          margin_requirement: marginRequirement,
          margin_used: marginUsed,
          positions,
          realized_gains: realizedGains
        }),
      });
      
      if (response.ok) {
        console.log('Portfolio saved successfully');
        setIsEditing(false);
      } else {
        console.error('Failed to save');
      }
    } catch (error) {
      console.error('Error saving portfolio:', error);
    }
  };

  const handleCancel = () => {
    setName(portfolio.name || '');
    setDescription(portfolio.description || '');
    setCash(portfolio.cash || 0);
    setMarginRequirement(portfolio.margin_requirement || 0.5);
    setMarginUsed(portfolio.margin_used || 0);
    setPositions(portfolio.positions || []);
    setRealizedGains(portfolio.realized_gains || []);
    setIsEditing(false);
  };

  const handleAddPosition = () => {
    if (newPosition.ticker) {
      setPositions([...positions, { ...newPosition }]);
      setNewPosition({
        ticker: '',
        long: 0,
        short: 0,
        long_cost_basis: 0,
        short_cost_basis: 0,
        short_margin_used: 0
      });
      setShowAddPosition(false);
    }
  };

  const handleRemovePosition = (index: number) => {
    const newPositions = [...positions];
    newPositions.splice(index, 1);
    setPositions(newPositions);
  };

  const handleAddGain = () => {
    if (newGain.ticker) {
      setRealizedGains([...realizedGains, { ...newGain }]);
      setNewGain({
        ticker: '',
        long: 0,
        short: 0
      });
      setShowAddGain(false);
    }
  };

  const handleRemoveGain = (index: number) => {
    const newGains = [...realizedGains];
    newGains.splice(index, 1);
    setRealizedGains(newGains);
  };

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h2 className="text-2xl font-bold">Portfolio Configuration</h2>
        <div className="space-x-2">
          {isEditing ? (
            <>
              <Button onClick={handleSave} size="sm">
                Save
              </Button>
              <Button onClick={handleCancel} variant="outline" size="sm">
                Cancel
              </Button>
            </>
          ) : (
            <Button onClick={() => setIsEditing(true)} size="sm">
              Edit
            </Button>
          )}
        </div>
      </div>

      <Alert>
        <AlertCircle className="h-4 w-4" />
        <AlertDescription>
          Changes to the portfolio will affect trading behavior. Please adjust carefully.
        </AlertDescription>
      </Alert>

      {/* Portfolio Info */}
      <Card>
        <CardHeader>
          <CardTitle>Portfolio Information</CardTitle>
          <CardDescription>Basic portfolio configuration</CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div>
              <Label htmlFor="name">Name</Label>
              <Input
                id="name"
                value={name}
                onChange={(e) => setName(e.target.value)}
                disabled={!isEditing}
              />
            </div>
            <div>
              <Label htmlFor="description">Description</Label>
              <Input
                id="description"
                value={description || ''}
                onChange={(e) => setDescription(e.target.value)}
                disabled={!isEditing}
              />
            </div>
            <div>
              <Label htmlFor="cash">Cash Balance</Label>
              <Input
                id="cash"
                type="number"
                step="0.01"
                value={cash}
                onChange={(e) => setCash(Number(e.target.value))}
                disabled={!isEditing}
              />
            </div>
            <div>
              <Label htmlFor="marginRequirement">Margin Requirement</Label>
              <Input
                id="marginRequirement"
                type="number"
                step="0.01"
                value={marginRequirement}
                onChange={(e) => setMarginRequirement(Number(e.target.value))}
                disabled={!isEditing}
              />
            </div>
            <div>
              <Label htmlFor="marginUsed">Margin Used</Label>
              <Input
                id="marginUsed"
                type="number"
                step="0.01"
                value={marginUsed}
                onChange={(e) => setMarginUsed(Number(e.target.value))}
                disabled={!isEditing}
              />
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Position Management */}
      <Card>
        <CardHeader>
          <div className="flex justify-between items-center">
            <div>
              <CardTitle>Position Management</CardTitle>
              <CardDescription>View and manage positions in the portfolio</CardDescription>
            </div>
            {isEditing && (
              <Dialog open={showAddPosition} onOpenChange={setShowAddPosition}>
                <DialogTrigger asChild>
                  <Button size="sm" variant="outline">
                    <Plus className="w-4 h-4 mr-2" />
                    Add Position
                  </Button>
                </DialogTrigger>
                <DialogContent>
                  <DialogHeader>
                    <DialogTitle>Add New Position</DialogTitle>
                  </DialogHeader>
                  <div className="space-y-4">
                    <div>
                      <Label htmlFor="ticker">Ticker</Label>
                      <Input
                        id="ticker"
                        value={newPosition.ticker || ''}
                        onChange={(e) => setNewPosition({ ...newPosition, ticker: e.target.value.toUpperCase() })}
                        placeholder="e.g. AAPL"
                      />
                    </div>
                    <div>
                      <Label htmlFor="long">Long Shares</Label>
                      <Input
                        id="long"
                        type="number"
                        value={newPosition.long || ''}
                        onChange={(e) => setNewPosition({ ...newPosition, long: Number(e.target.value) })}
                        placeholder="Number of shares"
                      />
                    </div>
                    <div>
                      <Label htmlFor="short">Short Shares</Label>
                      <Input
                        id="short"
                        type="number"
                        value={newPosition.short || ''}
                        onChange={(e) => setNewPosition({ ...newPosition, short: Number(e.target.value) })}
                        placeholder="Number of shares"
                      />
                    </div>
                    <div>
                      <Label htmlFor="long_cost_basis">Long Cost Basis</Label>
                      <Input
                        id="long_cost_basis"
                        type="number"
                        step="0.01"
                        value={newPosition.long_cost_basis || ''}
                        onChange={(e) => setNewPosition({ ...newPosition, long_cost_basis: Number(e.target.value) })}
                        placeholder="Average cost per share"
                      />
                    </div>
                    <div>
                      <Label htmlFor="short_cost_basis">Short Cost Basis</Label>
                      <Input
                        id="short_cost_basis"
                        type="number"
                        step="0.01"
                        value={newPosition.short_cost_basis || ''}
                        onChange={(e) => setNewPosition({ ...newPosition, short_cost_basis: Number(e.target.value) })}
                        placeholder="Average price per share"
                      />
                    </div>
                    <div>
                      <Label htmlFor="short_margin_used">Short Margin Used</Label>
                      <Input
                        id="short_margin_used"
                        type="number"
                        step="0.01"
                        value={newPosition.short_margin_used || ''}
                        onChange={(e) => setNewPosition({ ...newPosition, short_margin_used: Number(e.target.value) })}
                        placeholder="Dollars of margin used"
                      />
                    </div>
                    <div className="flex justify-end space-x-2">
                      <Button variant="outline" onClick={() => setShowAddPosition(false)}>
                        Cancel
                      </Button>
                      <Button onClick={handleAddPosition}>
                        Add
                      </Button>
                    </div>
                  </div>
                </DialogContent>
              </Dialog>
            )}
          </div>
        </CardHeader>
        <CardContent>
          {positions.length > 0 ? (
            <Table>
              <TableHeader>
                <TableRow>
                  <TableHead>Ticker</TableHead>
                  <TableHead>Long</TableHead>
                  <TableHead>Short</TableHead>
                  <TableHead>Long Cost Basis</TableHead>
                  <TableHead>Short Cost Basis</TableHead>
                  <TableHead>Short Margin Used</TableHead>
                  {isEditing && <TableHead>Actions</TableHead>}
                </TableRow>
              </TableHeader>
              <TableBody>
                {positions.map((position, index) => (
                  <TableRow key={`${position.ticker}-${index}`}>
                    <TableCell className="font-medium">{position.ticker}</TableCell>
                    <TableCell>{position.long}</TableCell>
                    <TableCell>{position.short}</TableCell>
                    <TableCell>{position.long_cost_basis.toFixed(2)}</TableCell>
                    <TableCell>{position.short_cost_basis.toFixed(2)}</TableCell>
                    <TableCell>{position.short_margin_used.toFixed(2)}</TableCell>
                    {isEditing && (
                      <TableCell>
                        <Button
                          size="sm"
                          variant="ghost"
                          onClick={() => handleRemovePosition(index)}
                        >
                          <Trash2 className="w-4 h-4" />
                        </Button>
                      </TableCell>
                    )}
                  </TableRow>
                ))}
              </TableBody>
            </Table>
          ) : (
            <div className="text-center py-8 text-muted-foreground">
              <p>No positions yet</p>
              {isEditing && (
                <Button
                  variant="outline"
                  className="mt-2"
                  onClick={() => setShowAddPosition(true)}
                >
                  <Plus className="w-4 h-4 mr-2" />
                  Add First Position
                </Button>
              )}
            </div>
          )}
        </CardContent>
      </Card>

      {/* Realized Gains Management */}
      <Card>
        <CardHeader>
          <div className="flex justify-between items-center">
            <div>
              <CardTitle>Realized Gains</CardTitle>
              <CardDescription>View and manage realized gains by ticker</CardDescription>
            </div>
            {isEditing && (
              <Dialog open={showAddGain} onOpenChange={setShowAddGain}>
                <DialogTrigger asChild>
                  <Button size="sm" variant="outline">
                    <Plus className="w-4 h-4 mr-2" />
                    Add Gain
                  </Button>
                </DialogTrigger>
                <DialogContent>
                  <DialogHeader>
                    <DialogTitle>Add Realized Gain</DialogTitle>
                  </DialogHeader>
                  <div className="space-y-4">
                    <div>
                      <Label htmlFor="gainTicker">Ticker</Label>
                      <Input
                        id="gainTicker"
                        value={newGain.ticker || ''}
                        onChange={(e) => setNewGain({ ...newGain, ticker: e.target.value.toUpperCase() })}
                        placeholder="e.g. AAPL"
                      />
                    </div>
                    <div>
                      <Label htmlFor="longGain">Long Gain</Label>
                      <Input
                        id="longGain"
                        type="number"
                        step="0.01"
                        value={newGain.long || ''}
                        onChange={(e) => setNewGain({ ...newGain, long: Number(e.target.value) })}
                        placeholder="Realized gain from long positions"
                      />
                    </div>
                    <div>
                      <Label htmlFor="shortGain">Short Gain</Label>
                      <Input
                        id="shortGain"
                        type="number"
                        step="0.01"
                        value={newGain.short || ''}
                        onChange={(e) => setNewGain({ ...newGain, short: Number(e.target.value) })}
                        placeholder="Realized gain from short positions"
                      />
                    </div>
                    <div className="flex justify-end space-x-2">
                      <Button variant="outline" onClick={() => setShowAddGain(false)}>
                        Cancel
                      </Button>
                      <Button onClick={handleAddGain}>
                        Add
                      </Button>
                    </div>
                  </div>
                </DialogContent>
              </Dialog>
            )}
          </div>
        </CardHeader>
        <CardContent>
          {realizedGains.length > 0 ? (
            <Table>
              <TableHeader>
                <TableRow>
                  <TableHead>Ticker</TableHead>
                  <TableHead>Long Gain</TableHead>
                  <TableHead>Short Gain</TableHead>
                  {isEditing && <TableHead>Actions</TableHead>}
                </TableRow>
              </TableHeader>
              <TableBody>
                {realizedGains.map((gain, index) => (
                  <TableRow key={`${gain.ticker}-${index}`}>
                    <TableCell className="font-medium">{gain.ticker}</TableCell>
                    <TableCell>{gain.long.toFixed(2)}</TableCell>
                    <TableCell>{gain.short.toFixed(2)}</TableCell>
                    {isEditing && (
                      <TableCell>
                        <Button
                          size="sm"
                          variant="ghost"
                          onClick={() => handleRemoveGain(index)}
                        >
                          <Trash2 className="w-4 h-4" />
                        </Button>
                      </TableCell>
                    )}
                  </TableRow>
                ))}
              </TableBody>
            </Table>
          ) : (
            <div className="text-center py-8 text-muted-foreground">
              <p>No realized gains yet</p>
              {isEditing && (
                <Button
                  variant="outline"
                  className="mt-2"
                  onClick={() => setShowAddGain(true)}
                >
                  <Plus className="w-4 h-4 mr-2" />
                  Add First Gain
                </Button>
              )}
            </div>
          )}
        </CardContent>
      </Card>
    </div>
  );
}
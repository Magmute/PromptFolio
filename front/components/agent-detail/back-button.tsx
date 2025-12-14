'use client';

import { useRouter } from 'next/navigation';
import { ArrowLeft } from 'lucide-react';
import { Button } from '@/components/ui/button';

interface BackButtonProps {
  projectId: string;
  className?: string;
}

export default function BackButton({ projectId, className }: BackButtonProps) {
  const router = useRouter();

  return (
    <Button
      variant="ghost"
      size="sm"
      onClick={() => router.push(`/agents?project=${projectId}`)}
      className={className}
    >
      <ArrowLeft className="h-4 w-4 mr-2" />
      Back to Agents
    </Button>
  );
}

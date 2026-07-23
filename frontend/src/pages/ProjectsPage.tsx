import { FormEvent, useState } from 'react';
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import { Link } from 'react-router-dom';
import { createProject, listProjects } from '../services/projectService';
import { EmptyState } from '../components/shared/EmptyState';
import { LoadingState } from '../components/shared/LoadingState';

export function ProjectsPage() {
  const queryClient = useQueryClient();
  const [name, setName] = useState('');
  const [description, setDescription] = useState('');
  const projects = useQuery({ queryKey: ['projects'], queryFn: listProjects });
  const createMutation = useMutation({
    mutationFn: createProject,
    onSuccess: () => {
      setName('');
      setDescription('');
      void queryClient.invalidateQueries({ queryKey: ['projects'] });
    }
  });

  function handleSubmit(event: FormEvent) {
    event.preventDefault();
    if (!name.trim()) return;
    createMutation.mutate({ name, description });
  }

  return (
    <div className="page-stack">
      <form className="inline-form" onSubmit={handleSubmit}>
        <input value={name} onChange={(event) => setName(event.target.value)} placeholder="Nome do projeto" />
        <input value={description} onChange={(event) => setDescription(event.target.value)} placeholder="Descricao" />
        <button type="submit" disabled={createMutation.isPending}>Criar</button>
      </form>
      {projects.isLoading ? <LoadingState /> : null}
      {!projects.data?.length && !projects.isLoading ? <EmptyState label="Nenhum projeto cadastrado" /> : null}
      <div className="project-grid">
        {projects.data?.map((project) => (
          <Link className="project-item" key={project.id} to={`/projects/${project.id}`}>
            <strong>{project.name}</strong>
            <span>{project.description || 'Sem descricao'}</span>
            <small>{new Date(project.created_at).toLocaleString()}</small>
          </Link>
        ))}
      </div>
    </div>
  );
}
